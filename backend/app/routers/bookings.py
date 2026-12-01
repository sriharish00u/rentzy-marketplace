import random
import string
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from app.db.mongo import get_db
from app.core.deps import get_current_user, require_roles
from app.core.roles import ADMIN, OWNER, CUSTOMER
from app.models.common import serialize_doc
from app.services.booking_service import dates_overlap, ACTIVE_STATUSES, compute_total

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

def generate_tracking_id():
    suffix = ''.join(random.choices(string.digits, k=6))
    return f"RZ-TRK-{suffix}"


async def check_availability(db, product_id: str, start: str, end: str, exclude_booking_id: str | None = None):
    async for b in db.bookings.find({"product_id": product_id, "status": {"$in": list(ACTIVE_STATUSES)}}):
        if exclude_booking_id and str(b["_id"]) == exclude_booking_id:
            continue
        if dates_overlap(start, end, b["start_date"], b["end_date"]):
            return False
    return True


@router.get("")
async def list_bookings(user=Depends(get_current_user), as_owner: bool = False, as_renter: bool = False):
    db = get_db()
    role = user.get("role")
    uid = str(user["_id"])
    filt = {}
    if role == ADMIN:
        filt = {}
    elif as_owner:
        filt = {"owner_id": uid}
    elif as_renter:
        filt = {"customer_id": uid}
    elif role == CUSTOMER:
        filt = {"customer_id": uid}
    elif role == OWNER:
        filt = {"owner_id": uid}
    else:
        # Unified 'user' role: list bookings where user is either customer or owner
        filt = {"$or": [{"customer_id": uid}, {"owner_id": uid}]}
    items = []
    async for b in db.bookings.find(filt).sort("created_at", -1):
        items.append(serialize_doc(b))
    return items


@router.get("/{booking_id}")
async def get_booking(booking_id: str, user=Depends(get_current_user)):
    if not ObjectId.is_valid(booking_id):
        raise HTTPException(status_code=400, detail="Invalid id")
    db = get_db()
    b = await db.bookings.find_one({"_id": ObjectId(booking_id)})
    if not b:
        raise HTTPException(status_code=404, detail="Not found")
    uid = str(user["_id"])
    if user["role"] != ADMIN and uid not in {b.get("customer_id"), b.get("owner_id")}:
        raise HTTPException(status_code=403, detail="Forbidden")
    return serialize_doc(b)


@router.post("/check-availability")
async def availability(payload: dict):
    db = get_db()
    product_id = payload.get("product_id")
    start = payload.get("start_date")
    end = payload.get("end_date")
    if not product_id or not start or not end:
        raise HTTPException(status_code=400, detail="product_id, start_date, end_date required")
    ok = await check_availability(db, product_id, start, end)
    return {"available": ok}


@router.post("")
async def create_booking(payload: dict, user=Depends(require_roles(CUSTOMER, OWNER, ADMIN))):
    db = get_db()
    product_id = payload.get("product_id")
    if not product_id or not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Valid product_id required")
    product = await db.products.find_one({"_id": ObjectId(product_id), "status": "approved"})
    if not product:
        raise HTTPException(status_code=404, detail="Product not available")
    if str(product.get("owner_id")) == str(user["_id"]):
        raise HTTPException(status_code=400, detail="Cannot book your own product")
    start = payload.get("start_date")
    end = payload.get("end_date")
    if not start or not end or start > end:
        raise HTTPException(status_code=400, detail="Invalid dates")
    ok = await check_availability(db, product_id, start, end)
    if not ok:
        raise HTTPException(status_code=409, detail="Product not available for selected dates")
    duration_unit = payload.get("duration_unit", "day")
    if duration_unit not in {"hour", "day", "week", "month"}:
        raise HTTPException(status_code=400, detail="Invalid duration_unit")
    try:
        duration = int(payload.get("duration", 1))
    except (TypeError, ValueError):
        raise HTTPException(status_code=400, detail="Invalid duration")
    if duration < 1 or duration > 365:
        raise HTTPException(status_code=400, detail="Duration must be between 1 and 365")
    totals = compute_total(product.get("pricing", {}), duration_unit, duration, float(product.get("deposit", 0)))
    tracking_id = generate_tracking_id()
    doc = {
        "product_id": product_id,
        "product_title": product.get("title"),
        "product_image": (product.get("images") or [None])[0],
        "owner_id": str(product.get("owner_id")),
        "customer_id": str(user["_id"]),
        "customer_name": user.get("name"),
        "tracking_id": tracking_id,
        "start_date": start,
        "end_date": end,
        "duration_unit": duration_unit,
        "duration": duration,
        "pricing_breakdown": totals,
        "status": "confirmed",  # Bookings are auto-confirmed immediately upon booking
        "payment_status": "unpaid",
        "refund_status": "pending",
        "notes": payload.get("notes", ""),
        "tracking_history": [
            {"step": "confirmed", "title": "Booking Auto-Confirmed", "time": datetime.now(timezone.utc).isoformat()}
        ],
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }
    res = await db.bookings.insert_one(doc)
    doc["_id"] = res.inserted_id
    return serialize_doc(doc)


@router.patch("/{booking_id}/status")
async def update_booking_status(booking_id: str, payload: dict, user=Depends(get_current_user)):
    if not ObjectId.is_valid(booking_id):
        raise HTTPException(status_code=400, detail="Invalid id")
    db = get_db()
    b = await db.bookings.find_one({"_id": ObjectId(booking_id)})
    if not b:
        raise HTTPException(status_code=404, detail="Not found")
    uid = str(user["_id"])
    role = user["role"]
    is_owner = uid == str(b.get("owner_id"))
    is_customer = uid == str(b.get("customer_id"))
    if role != ADMIN and not (is_owner or is_customer):
        raise HTTPException(status_code=403, detail="Not authorized to update this booking")
    new_status = payload.get("status")
    
    # 7-stage user order tracking pipeline:
    # confirmed -> transit -> received_by_cus -> resent -> return_transit -> received_by_owner -> refunded
    allowed = {
        "pending", "approved", "rejected", "payment_pending", "confirmed",
        "transit", "in_transit",
        "received_by_cus", "active",
        "resent", "return_requested",
        "return_transit",
        "received_by_owner", "returned", "inspection_pending",
        "refunded", "completed", "cancelled", "dispute"
    }
    if new_status not in allowed:
        raise HTTPException(status_code=400, detail="Invalid status")

    owner_only = {"approved", "rejected", "transit", "in_transit", "return_transit", "received_by_owner", "returned", "inspection_pending", "refunded", "completed"}
    customer_only = {"received_by_cus", "active", "resent", "return_requested", "cancelled"}
    if role != ADMIN:
        if new_status in owner_only and not is_owner:
            raise HTTPException(status_code=403, detail="Only the owner can perform this stage update")
        if new_status in customer_only and not is_customer:
            raise HTTPException(status_code=403, detail="Only the customer can perform this stage update")

    update_fields = {"status": new_status, "updated_at": datetime.now(timezone.utc)}
    
    # Automatically handle deposit refund bookkeeping when item is received by owner
    if new_status in {"received_by_owner", "refunded"}:
        deposit_val = b.get("pricing_breakdown", {}).get("deposit", 0)
        update_fields["refund_status"] = "refunded"
        update_fields["deposit_refund_amount"] = deposit_val
        update_fields["deposit_refund_date"] = datetime.now(timezone.utc).isoformat()
        if new_status == "received_by_owner":
            new_status = "refunded"
            update_fields["status"] = "refunded"

    # Append to tracking history
    history = b.get("tracking_history") or []
    history.append({
        "step": new_status,
        "note": payload.get("note", f"Order progressed to {new_status}"),
        "updated_by": user.get("name", "User"),
        "time": datetime.now(timezone.utc).isoformat()
    })
    update_fields["tracking_history"] = history

    await db.bookings.update_one({"_id": ObjectId(booking_id)}, {"$set": update_fields})
    return {"ok": True, "status": new_status, "tracking_id": b.get("tracking_id")}
