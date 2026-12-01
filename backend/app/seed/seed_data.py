from datetime import datetime, timezone
from app.db.mongo import get_db
from app.core.security import hash_password

CATEGORIES = [
    {"name": "Electronics", "slug": "electronics", "icon": "devices", "active": True},
    {"name": "Vehicles", "slug": "vehicles", "icon": "directions_car", "active": True},
    {"name": "Tools", "slug": "tools", "icon": "construction", "active": True},
    {"name": "Furniture", "slug": "furniture", "icon": "chair", "active": True},
    {"name": "Event Equipment", "slug": "event-equipment", "icon": "celebration", "active": True},
]

# Two curated products per category slug
CATEGORY_PRODUCTS = {
    "apartments": [
        ("2BHK Fully Furnished High-Rise Flat", "24th floor panoramic city view with Wi-Fi, modular kitchen, AC, and clubhouse access.", "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?w=800&q=80", "Bellandur, Bangalore", {"hour": 0, "day": 2800, "week": 17000, "month": 52000}, 25000),
        ("1BHK Scandinavian Loft Apartment", "Bright sunlit studio loft with dedicated work desk, smart TV, and covered parking.", "https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=800&q=80", "Indiranagar, Bangalore", {"hour": 0, "day": 2100, "week": 13000, "month": 38000}, 15000),
    ],
    "bikes": [
        ("Royal Enfield Himalayan 450", "Dual-sport adventure motorcycle with touring windscreen, pannier mounts, and ABS.", "https://images.unsplash.com/photo-1558981403-c5f9899a28bc?w=800&q=80", "Koramangala, Bangalore", {"hour": 250, "day": 1400, "week": 8500, "month": 26000}, 5000),
        ("KTM Duke 390 Gen 3 Street Bike", "Quickshifter+, cornering ABS, TFT display, and helmet included for city & highway rides.", "https://images.unsplash.com/photo-1568772585407-9361f9bf3a87?w=800&q=80", "RS Puram, Coimbatore", {"hour": 220, "day": 1200, "week": 7200, "month": 22000}, 5000),
    ],
    "cars": [
        ("Mahindra Thar 4x4 Hard Top Automatic", "Diesel 4x4 automatic SUV with Apple CarPlay, cruise control, and all-terrain tyres.", "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?w=800&q=80", "Bandra West, Mumbai", {"hour": 450, "day": 3200, "week": 19000, "month": 60000}, 10000),
        ("Hyundai Ioniq 5 Electric Long Range", "Zero-emission EV crossover with fast-charging cable, panoramic roof, and ADAS.", "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=800&q=80", "HSR Layout, Bangalore", {"hour": 500, "day": 3600, "week": 21000, "month": 65000}, 12000),
    ],
    "construction-equipment": [
        ("Honda Petrol Concrete Vibrator + Screed", "High-frequency poker vibrator with 4m shaft for slab & column concrete compaction.", "https://images.unsplash.com/photo-1581094288338-2314dddb7ece?w=800&q=80", "Peenya, Bangalore", {"hour": 250, "day": 1500, "week": 8000, "month": 24000}, 5000),
        ("Hilti TE 70-ATC Heavy Rotary Hammer", "SDS-Max demolition & drilling hammer with active torque control and chisel set.", "https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=80", "Peelamedu, Coimbatore", {"hour": 200, "day": 1200, "week": 6500, "month": 20000}, 4000),
    ],
    "content-creation-equipment": [
        ("Aputure 600d Pro LED Light + Dome III", "600W daylight COB studio light with Light Dome III softbox and heavy-duty C-stand.", "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&q=80", "Andheri West, Mumbai", {"hour": 300, "day": 1800, "week": 9500, "month": 28000}, 6000),
        ("Rode RodeCaster Pro II Podcast Studio", "4-channel integrated audio console with 2x PodMics, boom arms, and XLR cables.", "https://images.unsplash.com/photo-1590602847861-f357a9332bbc?w=800&q=80", "Indiranagar, Bangalore", {"hour": 220, "day": 1300, "week": 7000, "month": 21000}, 5000),
    ],
    "electronics": [
        ("Sony Alpha A7 IV Mirrorless Camera Kit", "33MP full-frame sensor, 24-70mm f/2.8 GM II lens, 2 batteries, and dual 128GB V90 cards.", "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&q=80", "RS Puram, Coimbatore", {"hour": 200, "day": 1500, "week": 8000, "month": 25000}, 5000),
        ("DJI Mini 4 Pro Fly More Combo Drone", "Sub-249g 4K/60fps HDR drone with RC 2 screen controller and 3 intelligent flight batteries.", "https://images.unsplash.com/photo-1508614589041-895b88991e3e?w=800&q=80", "Bandra West, Mumbai", {"hour": 300, "day": 1800, "week": 9800, "month": 30000}, 8000),
    ],
    "electronics-gadgets": [
        ("Apple MacBook Pro 16 M3 Max (64GB)", "16-inch Liquid Retina XDR workstation ready for 4K video editing and AI workloads.", "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&q=80", "Koramangala, Bangalore", {"hour": 350, "day": 2200, "week": 12000, "month": 36000}, 10000),
        ("Sony FX3 Full-Frame Cinema Camera", "4K 120fps cinema line body with XLR top handle, CFexpress Type A cards, and cage.", "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&q=80", "T Nagar, Chennai", {"hour": 400, "day": 2600, "week": 14500, "month": 44000}, 12000),
    ],
    "event-equipment": [
        ("JBL EON715 PA Speaker Pair + Mixer", "Two 1300W powered 15-inch PA speakers with 8-channel Bluetooth mixer and stands.", "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=800&q=80", "Gandhipuram, Coimbatore", {"hour": 300, "day": 1800, "week": 9500, "month": 28000}, 5000),
        ("Epson EB-FH52 Full HD Event Projector", "4000-lumen wireless event projector with 120-inch foldable tripod screen.", "https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?w=800&q=80", "Race Course, Coimbatore", {"hour": 200, "day": 1200, "week": 6200, "month": 18000}, 4000),
    ],
    "event-party-equipment": [
        ("Full Stage DMX Moving Head Lighting Rig", "4x LED beam moving heads, DMX controller, truss stand, and haze machine.", "https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=800&q=80", "Jubilee Hills, Hyderabad", {"hour": 450, "day": 2800, "week": 15000, "month": 42000}, 8000),
        ("JBL VRX Line Array Party Sound System", "Dual 18-inch subwoofers + line array tops for weddings, sangeet, and outdoor parties.", "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=800&q=80", "Anna Nagar, Chennai", {"hour": 550, "day": 3500, "week": 18000, "month": 50000}, 10000),
    ],
    "fashion-occasion-wear": [
        ("Heritage Crimson Embroidered Bridal Lehenga", "Hand-zardozi designer bridal lehenga with double dupatta, dry-cleaned after each rental.", "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=800&q=80", "South Extension, Delhi", {"hour": 0, "day": 3500, "week": 12000, "month": 30000}, 8000),
        ("Midnight Wool Tailored Tuxedo Set", "Slim-fit Italian wool tuxedo jacket, trousers, bow tie, and pocket square (Size 40R).", "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=800&q=80", "Bandra, Mumbai", {"hour": 0, "day": 1400, "week": 5500, "month": 15000}, 3500),
    ],
    "furniture": [
        ("Herman Miller Aeron Ergonomic Task Chair", "Size B graphite mesh office chair with PostureFit SL lumbar support and adjustable arms.", "https://images.unsplash.com/photo-1580481077195-c3a821a506cb?w=800&q=80", "Whitefield, Bangalore", {"hour": 0, "day": 350, "week": 1800, "month": 5500}, 4000),
        ("Solid Sheesham Wood 6-Seater Dining Set", "Handcrafted solid rosewood dining table with 6 cushioned chairs for home events or staging.", "https://images.unsplash.com/photo-1617806118233-18e1de247200?w=800&q=80", "Adyar, Chennai", {"hour": 0, "day": 600, "week": 3000, "month": 8500}, 5000),
    ],
    "gaming-equipment": [
        ("Sony PlayStation 5 + 2 DualSense Controllers", "PS5 console with 2 controllers, charging dock, and 5 pre-loaded multiplayer titles.", "https://images.unsplash.com/photo-1606813907291-d86efa9b94db?w=800&q=80", "Indiranagar, Bangalore", {"hour": 120, "day": 750, "week": 3800, "month": 11000}, 4000),
        ("Meta Quest 3 VR Headset (512GB) Bundle", "Mixed-reality standalone VR headset with Elite Strap and carrying case.", "https://images.unsplash.com/photo-1622979135225-d2ba269bc1df?w=800&q=80", "Powai, Mumbai", {"hour": 150, "day": 950, "week": 4800, "month": 14000}, 5000),
    ],
    "gardening-tools": [
        ("Stihl FS 120 Petrol Brushcutter & Trimmer", "High-torque 2-stroke grass & brush cutter with metal blade and nylon spool head.", "https://images.unsplash.com/photo-1592417817098-8f3d6ef23a23?w=800&q=80", "Whitefield, Bangalore", {"hour": 80, "day": 500, "week": 2400, "month": 7000}, 2500),
        ("Karcher K7 Smart Control Pressure Washer", "180-bar high-pressure jet washer with patio surface cleaner attachment.", "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=800&q=80", "Koramangala, Bangalore", {"hour": 90, "day": 600, "week": 2900, "month": 8500}, 3000),
    ],
    "hobby-related-items": [
        ("Celestron NexStar 8SE Computerized Telescope", "8-inch Schmidt-Cassegrain GoTo telescope with 40,000+ object database and tripod.", "https://images.unsplash.com/photo-1506703719100-a0f3a48c0f86?w=800&q=80", "Jayanagar, Bangalore", {"hour": 150, "day": 900, "week": 4500, "month": 13000}, 5000),
        ("Bambu Lab X1-Carbon Combo 3D Printer", "High-speed CoreXY multi-color 3D printer with AMS unit and 2 PLA filament spools.", "https://images.unsplash.com/photo-1581092160607-ee22621dd758?w=800&q=80", "HSR Layout, Bangalore", {"hour": 120, "day": 800, "week": 4200, "month": 12000}, 5000),
    ],
    "home-appliances": [
        ("LG 594L Side-by-Side Inverter Refrigerator", "Frost-free stainless steel smart refrigerator ideal for temporary stays or events.", "https://images.unsplash.com/photo-1584269600464-37b1b58a9fe7?w=800&q=80", "Velachery, Chennai", {"hour": 0, "day": 400, "week": 2000, "month": 5500}, 4000),
        ("Dyson V12 Detect Slim Cordless Vacuum", "Laser dust detection stick vacuum with HEPA filtration and motorized brush heads.", "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=800&q=80", "Indiranagar, Bangalore", {"hour": 80, "day": 500, "week": 2600, "month": 7500}, 4000),
    ],
    "houses": [
        ("3BHK Independent Luxury Villa with Lawn", "Private gated villa with landscaped lawn, modular kitchen, and 3-car driveway.", "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=800&q=80", "Sarjapur Road, Bangalore", {"hour": 0, "day": 5500, "week": 34000, "month": 110000}, 40000),
        ("Heritage Courtyard Independent Home", "Spacious 4-bedroom courtyard residence suitable for family stays and film shoots.", "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800&q=80", "Race Course, Coimbatore", {"hour": 0, "day": 6500, "week": 38000, "month": 125000}, 45000),
    ],
    "industrial-machinery": [
        ("Kirloskar 25 kVA Silent Diesel Generator", "Acoustic canopy DG set with AMF panel, continuous-duty rated for events & sites.", "https://images.unsplash.com/photo-1581092335397-9583fe92d232?w=800&q=80", "Peenya, Bangalore", {"hour": 350, "day": 2600, "week": 14000, "month": 45000}, 12000),
        ("Godrej 2.5 Ton Hydraulic Pallet Truck", "Heavy-duty steel chassis hand pallet jack with polyurethane warehouse rollers.", "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800&q=80", "Gandhipuram, Coimbatore", {"hour": 80, "day": 550, "week": 2600, "month": 7800}, 3000),
    ],
    "land": [
        ("1.5 Acre Gated Event Lawn & Open Space", "Levelled grass lawn with perimeter lighting, 3-phase power, and 120-car parking.", "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=800&q=80", "Yelahanka, Bangalore", {"hour": 1500, "day": 12000, "week": 65000, "month": 220000}, 25000),
        ("5000 Sq.Ft Commercial Exhibition Plot", "Paved highway-facing open ground for weekend flea markets, expos, and pop-ups.", "https://images.unsplash.com/photo-1628624747186-a941c476b7ef?w=800&q=80", "Avinashi Road, Coimbatore", {"hour": 900, "day": 6500, "week": 35000, "month": 115000}, 15000),
    ],
    "luxury-products": [
        ("Rolex Submariner Date 41mm Watch", "Authenticated luxury mechanical timepiece with original box for gala and shoot appearances.", "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=800&q=80", "Worli, Mumbai", {"hour": 0, "day": 4500, "week": 24000, "month": 75000}, 35000),
        ("Quilted Lambskin Designer Evening Bag", "Classic gold-hardware evening handbag with dustbag and authenticity certificate.", "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=800&q=80", "Vasant Vihar, Delhi", {"hour": 0, "day": 2500, "week": 13000, "month": 38000}, 20000),
    ],
    "musical-instruments": [
        ("Yamaha Clavinova CLP-745 Digital Piano", "88-key weighted wooden GrandTouch-S keyboard with bench and sustain pedals.", "https://images.unsplash.com/photo-1520523839898-507127053c37?w=800&q=80", "Mylapore, Chennai", {"hour": 150, "day": 1100, "week": 5500, "month": 16000}, 5000),
        ("Fender American Pro II Stratocaster", "Electric guitar with hard case, Fender Mustang amp, and braided instrument cable.", "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=800&q=80", "Bandra, Mumbai", {"hour": 120, "day": 850, "week": 4200, "month": 12500}, 4000),
    ],
    "office-business-equipment": [
        ("Canon imageRUNNER Multi-Function Copier", "High-speed A3/A4 duplex network printer, scanner, and copier for events & offices.", "https://images.unsplash.com/photo-1562774053-701939374585?w=800&q=80", "Guindy, Chennai", {"hour": 0, "day": 950, "week": 4800, "month": 14000}, 5000),
        ("BenQ 4K HDR Conference Projector", "3800-lumen business projector with HDMI wireless dongle and portable screen.", "https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?w=800&q=80", "MG Road, Bangalore", {"hour": 200, "day": 1200, "week": 6000, "month": 18000}, 4000),
    ],
    "pg-accommodations": [
        ("Private Single Occupancy AC PG Suite", "Fully furnished AC room with high-speed fiber Wi-Fi, housekeeping, and meals.", "https://images.unsplash.com/photo-1555854877-bab0e564b8d5?w=800&q=80", "BTM Layout, Bangalore", {"hour": 0, "day": 750, "week": 4500, "month": 14500}, 10000),
        ("Premium Twin-Sharing Coliving Pod", "Modern coliving space with ergonomic study desk, laundry, and 24/7 security.", "https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=800&q=80", "Saravanampatti, Coimbatore", {"hour": 0, "day": 550, "week": 3200, "month": 9500}, 6000),
    ],
    "rooms": [
        ("Sunlit Creative Studio Room", "Acoustic-treated daylight studio room with backdrop mounts and high-speed Wi-Fi.", "https://images.unsplash.com/photo-1598928506311-c55ded91a20c?w=800&q=80", "Hauz Khas, Delhi", {"hour": 300, "day": 1800, "week": 9500, "month": 28000}, 4000),
        ("Executive 8-Seater Meeting Room", "Soundproof glass boardroom with 65-inch 4K display, whiteboard, and espresso bar.", "https://images.unsplash.com/photo-1497366216548-37526070297c?w=800&q=80", "MG Road, Bangalore", {"hour": 450, "day": 2800, "week": 14000, "month": 42000}, 5000),
    ],
    "sports-fitness-equipment": [
        ("NordicTrack Commercial 2450 Treadmill", "4.0 CHP motor folding treadmill with incline/decline control and cushioned deck.", "https://images.unsplash.com/photo-1538805060514-97d9cc17730c?w=800&q=80", "Adyar, Chennai", {"hour": 0, "day": 450, "week": 2200, "month": 6500}, 4000),
        ("Olympic Barbell & 150kg Bumper Plate Set", "20kg competition barbell with rubberized bumper plates and heavy-duty squat rack.", "https://images.unsplash.com/photo-1584735935682-2f2b69dff9d2?w=800&q=80", "Koramangala, Bangalore", {"hour": 0, "day": 400, "week": 1900, "month": 5500}, 3500),
    ],
    "temporary-business-setups": [
        ("Modular 10x10ft Trade Show Expo Booth", "Aluminum octanorm exhibition stall with LED spotlights, counter, and 2 bar stools.", "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=800&q=80", "Pragati Maidan, Delhi", {"hour": 0, "day": 3200, "week": 16000, "month": 48000}, 10000),
        ("Mobile Barista Espresso Cart Setup", "Rolling stainless coffee cart with commercial espresso machine and grinder.", "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=800&q=80", "Indiranagar, Bangalore", {"hour": 600, "day": 4200, "week": 22000, "month": 65000}, 15000),
    ],
    "tools": [
        ("Bosch GBH 2-28 F Rotary Hammer Drill", "880W heavy-duty SDS-Plus hammer drill with masonry bits and carrying case.", "https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=80", "Peelamedu, Coimbatore", {"hour": 100, "day": 500, "week": 2500, "month": 8000}, 1500),
        ("DeWalt 20V Max XR Cordless Combo Kit", "Brushless hammer drill + impact driver with two 5.0Ah batteries and fast charger.", "https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=80", "Whitefield, Bangalore", {"hour": 120, "day": 650, "week": 3200, "month": 9500}, 2000),
    ],
    "travel-camping-gear": [
        ("Quechua 4-Person Blackout Camping Tent", "99% dark & cool Fresh & Black technology with 2-minute inflatable pitch.", "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?w=800&q=80", "Thane West, Mumbai", {"hour": 0, "day": 600, "week": 3000, "month": 8500}, 2000),
        ("EcoFlow River 2 Max Portable Power Station", "512Wh LiFePO4 solar generator with 500W AC outlets and USB-C PD fast charging.", "https://images.unsplash.com/photo-1478131143081-80f7f84ca84d?w=800&q=80", "Jayanagar, Bangalore", {"hour": 150, "day": 950, "week": 4800, "month": 14000}, 4000),
    ],
    "vehicles": [
        ("Toyota Innova Crysta 7-Seater MPV", "Diesel automatic highway cruiser with captain seats and dual-zone climate control.", "https://images.unsplash.com/photo-1549317661-bd82d8be633a?w=800&q=80", "Airport Road, Coimbatore", {"hour": 400, "day": 2800, "week": 16500, "month": 52000}, 8000),
        ("Ather 450X Gen 3 Electric Scooter", "146km certified range urban EV scooter with fast home charger and 2 helmets.", "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=800&q=80", "Indiranagar, Bangalore", {"hour": 100, "day": 550, "week": 3000, "month": 8500}, 2000),
    ],
}


async def seed():
    db = get_db()
    # Upsert baseline categories
    for c in CATEGORIES:
        await db.categories.update_one({"slug": c["slug"]}, {"$setOnInsert": c}, upsert=True)

    # Ensure demo owner exists for seeded catalog ownership
    owner_email = "owner@rental.local"
    owner = await db.users.find_one({"email": owner_email})
    if not owner:
        res = await db.users.insert_one({
            "name": "Demo Owner",
            "email": owner_email,
            "phone": "8888888888",
            "password_hash": hash_password("owner123"),
            "role": "owner",
            "kyc_status": "verified",
            "trust_score": 92,
            "blocked": False,
            "email_verified": True,
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc),
        })
        owner_id = str(res.inserted_id)
    else:
        owner_id = str(owner["_id"])

    # Ensure 2 seeded products exist for each active category when catalog is empty
    if await db.products.count_documents({}) == 0:
        await seed_two_per_category(db, owner_id)


async def seed_two_per_category(db, owner_id: str) -> int:
    """Seed up to 2 approved products for every active category in MongoDB."""
    inserted = 0
    now = datetime.now(timezone.utc)
    async for cat in db.categories.find({"active": {"$ne": False}}).sort("name", 1):
        cid = str(cat["_id"])
        cname = cat.get("name", "General")
        slug = cat.get("slug", "")
        existing_count = await db.products.count_documents({"category_id": cid})
        if existing_count >= 2:
            continue

        templates = CATEGORY_PRODUCTS.get(slug)
        if not templates:
            templates = [
                (f"Pro {cname} Kit - Standard", f"Verified {cname.lower()} rental package ready for immediate pickup.", "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=800&q=80", "Coimbatore", {"hour": 150, "day": 900, "week": 4500, "month": 14000}, 3000),
                (f"Premium {cname} Bundle - Deluxe", f"Commercial-grade {cname.lower()} bundle inspected and maintained.", "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=800&q=80", "Bangalore", {"hour": 220, "day": 1400, "week": 7000, "month": 21000}, 5000),
            ]

        needed = 2 - existing_count
        to_insert = []
        for title, desc, img, loc, pricing, deposit in templates[:needed]:
            # Skip if title already exists for this category
            if await db.products.find_one({"category_id": cid, "title": title}):
                continue
            to_insert.append({
                "owner_id": owner_id,
                "title": title,
                "description": desc,
                "category_id": cid,
                "category_name": cname,
                "images": [img],
                "location": loc,
                "pricing": pricing,
                "deposit": deposit,
                "availability": "available",
                "status": "approved",
                "rules": "Handle with care. Return on time in clean condition with all included accessories.",
                "created_at": now,
                "updated_at": now,
            })
        if to_insert:
            await db.products.insert_many(to_insert)
            inserted += len(to_insert)
    return inserted
