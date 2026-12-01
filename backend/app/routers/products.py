import re
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Query
from bson import ObjectId
from app.db.mongo import get_db
from app.core.deps import get_optional_user, require_roles
from app.core.roles import ADMIN, OWNER, CUSTOMER
from app.models.common import serialize_doc

router = APIRouter(prefix="/api/products", tags=["products"])

_HTTP_URL_RE = re.compile(r"^https?://[^\s<>\"']+$", re.IGNORECASE)
_DATA_IMAGE_RE = re.compile(r"^data:image/(png|jpeg|jpg|webp|gif);base64,[A-Za-z0-9+/=\s]+$", re.IGNORECASE)


def _validate_images(raw_images) -> list[str]:
    if raw_images is None:
        return []
    if not isinstance(raw_images, list):
        raise HTTPException(status_code=400, detail="images must be a list")
    if len(raw_images) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 images allowed")
    cleaned = []
    for item in raw_images:
        if not isinstance(item, str):
            raise HTTPException(status_code=400, detail="Invalid image entry")
        val = item.strip()
        if not val:
            continue
        if not (_HTTP_URL_RE.match(val) or _DATA_IMAGE_RE.match(val)):
            raise HTTPException(status_code=400, detail="Images must be http(s) URLs or base64 image data URIs")
        if "google.com/imgres" in val.lower() or "google.com/search" in val.lower():
            raise HTTPException(status_code=400, detail="Direct image URL required, not a Google search link")
        cleaned.append(val)
    return cleaned


def _non_negative_float(val, field_name: str) -> float:
    try:
        num = float(val or 0)
    except (TypeError, ValueError):
        raise HTTPException(status_code=400, detail=f"Invalid numeric value for {field_name}")
    if num < 0:
        raise HTTPException(status_code=400, detail=f"{field_name} cannot be negative")
    return num


def product_doc(payload: dict, owner_id: str) -> dict:
    pricing_raw = payload.get("pricing") if isinstance(payload.get("pricing"), dict) else {}
    return {
        "owner_id": owner_id,
        "title": str(payload.get("title", "")).strip(),
        "description": str(payload.get("description", "")).strip(),
        "category_id": payload.get("category_id"),
        "category_name": str(payload.get("category_name", "")).strip(),
        "images": _validate_images(payload.get("images", [])),
        "location": str(payload.get("location", "")).strip(),
        "pricing": {
            "hour": _non_negative_float(payload.get("price_hour") or pricing_raw.get("hour"), "price_hour"),
            "day": _non_negative_float(payload.get("price_day") or pricing_raw.get("day"), "price_day"),
            "week": _non_negative_float(payload.get("price_week") or pricing_raw.get("week"), "price_week"),
            "month": _non_negative_float(payload.get("price_month") or pricing_raw.get("month"), "price_month"),
        },
        "deposit": _non_negative_float(payload.get("deposit"), "deposit"),
        "availability": payload.get("availability", "available") if payload.get("availability", "available") in {"available", "unavailable"} else "available",
        "status": "approved",  # Instant live publishing - no admin approval required
        "rules": str(payload.get("rules", "")).strip(),
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }


_ACTIVE_RENTAL_STATUSES = ["confirmed", "transit", "received_by_cus", "active", "resent", "return_transit"]


async def _enrich_products(db, raw_products: list[dict], include_pii: bool) -> list[dict]:
    if not raw_products:
        return []
    owner_oids = list({
        ObjectId(str(p["owner_id"]))
        for p in raw_products
        if p.get("owner_id") and ObjectId.is_valid(str(p["owner_id"]))
    })
    prod_ids = [str(p["_id"]) for p in raw_products]

    owners_by_id = {}
    if owner_oids:
        async for owner in db.users.find({"_id": {"$in": owner_oids}}):
            owners_by_id[str(owner["_id"])] = owner

    bookings_by_pid = {}
    if prod_ids:
        async for active_b in db.bookings.find({
            "product_id": {"$in": prod_ids},
            "status": {"$in": _ACTIVE_RENTAL_STATUSES},
        }):
            bookings_by_pid.setdefault(active_b["product_id"], active_b)

    items = []
    for p in raw_products:
        doc = serialize_doc(p)
        owner = owners_by_id.get(str(p.get("owner_id", "")))
        if owner:
            doc["owner_name"] = owner.get("name")
            doc["owner_kyc"] = owner.get("kyc_status", "pending")
            if include_pii:
                doc["owner_email"] = owner.get("email")

        active_b = bookings_by_pid.get(str(p["_id"]))
        if active_b:
            booking_info = {
                "status": active_b.get("status"),
                "start_date": active_b.get("start_date"),
                "end_date": active_b.get("end_date"),
            }
            if include_pii:
                booking_info["id"] = str(active_b["_id"])
                booking_info["customer_name"] = active_b.get("customer_name")
                booking_info["tracking_id"] = active_b.get("tracking_id")
            doc["active_booking"] = booking_info
        items.append(doc)
    return items


@router.get("")
async def list_products(
    q: str | None = None,
    category_id: str | None = None,
    status: str | None = Query(default="approved"),
    owner_id: str | None = None,
    user=Depends(get_optional_user),
):
    db = get_db()
    is_admin = bool(user and user.get("role") == ADMIN)
    is_self_owner = bool(user and owner_id and owner_id == str(user["_id"]))
    filt = {}
    if is_admin or is_self_owner:
        if status:
            filt["status"] = status
    else:
        # Public catalog queries only ever return approved listings
        filt["status"] = "approved"
    if owner_id:
        filt["owner_id"] = owner_id
    if category_id:
        filt["category_id"] = category_id
    if q:
        filt["$or"] = [{"title": {"$regex": q, "$options": "i"}}, {"description": {"$regex": q, "$options": "i"}}, {"location": {"$regex": q, "$options": "i"}}]
    raw = await db.products.find(filt).sort("created_at", -1).to_list(length=500)
    return await _enrich_products(db, raw, include_pii=is_admin)


@router.get("/mine")
async def my_products(user=Depends(require_roles(CUSTOMER, OWNER, ADMIN))):
    db = get_db()
    filt = {} if user["role"] == "admin" else {"owner_id": str(user["_id"])}
    raw = await db.products.find(filt).sort("created_at", -1).to_list(length=500)
    return await _enrich_products(db, raw, include_pii=True)


@router.get("/{product_id}")
async def get_product(product_id: str):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid id")
    db = get_db()
    p = await db.products.find_one({"_id": ObjectId(product_id)})
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    owner = await db.users.find_one({"_id": ObjectId(p["owner_id"])}) if ObjectId.is_valid(str(p.get("owner_id",""))) else None
    p = serialize_doc(p)
    p["owner"] = {"id": str(owner["_id"]), "name": owner.get("name"), "kyc_status": owner.get("kyc_status"), "trust_score": owner.get("trust_score", 50)} if owner else None
    return p


@router.post("")
async def create_product(payload: dict, user=Depends(require_roles(CUSTOMER, OWNER, ADMIN))):
    db = get_db()
    doc = product_doc(payload, str(user["_id"]))
    if not doc["title"]:
        raise HTTPException(status_code=400, detail="Title required")
    doc["status"] = "approved"  # Always active & approved instantly
    res = await db.products.insert_one(doc)
    doc["_id"] = res.inserted_id
    return serialize_doc(doc)


@router.put("/{product_id}")
async def update_product(product_id: str, payload: dict, user=Depends(require_roles(CUSTOMER, OWNER, ADMIN))):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid id")
    db = get_db()
    p = await db.products.find_one({"_id": ObjectId(product_id)})
    if not p:
        raise HTTPException(status_code=404, detail="Not found")
    if user["role"] != "admin" and str(p.get("owner_id")) != str(user["_id"]):
        raise HTTPException(status_code=403, detail="Not your product")
    allowed = {"title","description","category_id","category_name","images","location","pricing","deposit","availability","rules","price_hour","price_day","price_week","price_month"}
    update = {k:v for k,v in payload.items() if k in allowed}
    if "images" in update:
        update["images"] = _validate_images(update["images"])
    if "deposit" in update:
        update["deposit"] = _non_negative_float(update["deposit"], "deposit")
    if "availability" in update and update["availability"] not in {"available", "unavailable"}:
        raise HTTPException(status_code=400, detail="Invalid availability value")
    if "pricing" in update and isinstance(update["pricing"], dict):
        update["pricing"] = {
            k: _non_negative_float(update["pricing"].get(k), f"pricing.{k}")
            for k in ["hour", "day", "week", "month"]
        }
    if any(k in update for k in ["price_hour","price_day","price_week","price_month"]):
        pricing = p.get("pricing",{})
        for k in ["hour","day","week","month"]:
            pk = f"price_{k}"
            if pk in update:
                pricing[k] = _non_negative_float(update.pop(pk), pk)
        update["pricing"] = pricing
    update["updated_at"] = datetime.now(timezone.utc)
    await db.products.update_one({"_id": ObjectId(product_id)}, {"$set": update})
    return serialize_doc(await db.products.find_one({"_id": ObjectId(product_id)}))


@router.delete("/{product_id}")
async def delete_product(product_id: str, user=Depends(require_roles(CUSTOMER, OWNER, ADMIN))):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid id")
    db = get_db()
    p = await db.products.find_one({"_id": ObjectId(product_id)})
    if not p:
        raise HTTPException(status_code=404, detail="Not found")
    if user["role"] != "admin" and str(p.get("owner_id")) != str(user["_id"]):
        raise HTTPException(status_code=403, detail="Not your product")
    await db.products.delete_one({"_id": ObjectId(product_id)})
    return {"ok": True}


@router.patch("/{product_id}/status")
async def set_product_status(product_id: str, payload: dict, admin=Depends(require_roles(ADMIN))):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid id")
    status_val = payload.get("status")
    if status_val not in {"pending","approved","rejected","inactive"}:
        raise HTTPException(status_code=400, detail="Invalid status")
    db = get_db()
    await db.products.update_one({"_id": ObjectId(product_id)}, {"$set": {"status": status_val, "updated_at": datetime.now(timezone.utc)}})
    return {"ok": True, "status": status_val}
