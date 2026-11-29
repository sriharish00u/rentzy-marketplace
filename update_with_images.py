import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_enhanced_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette matching reference
    DARK_NAVY = RGBColor(0x1B, 0x24, 0x33)      # #1B2433
    CARD_BG = RGBColor(0x23, 0x2E, 0x40)        # #232E40
    ACCENT_CYAN = RGBColor(0x00, 0xC4, 0xCC)    # #00C4CC
    ACCENT_BLUE = RGBColor(0x00, 0x9B, 0xEA)    # #009BEA
    TEXT_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    TEXT_MUTED = RGBColor(0x94, 0xA3, 0xB8)     # #94A3B8
    TEXT_GREEN = RGBColor(0x10, 0xB9, 0x81)     # #10B981
    TEXT_AMBER = RGBColor(0xF5, 0x9E, 0x0B)     # #F59E0B
    BORDER_COLOR = RGBColor(0x33, 0x41, 0x55)

    def set_slide_background(slide, color):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_COLOR):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1.2)
        else:
            shape.line.fill.background()
        return shape

    def add_header(slide, category, title, subtitle=None):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = category.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = ACCENT_CYAN
        p0.space_after = Pt(4)

        p1 = tf.add_paragraph()
        p1.text = title
        p1.font.size = Pt(24)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE
        p1.space_after = Pt(2)

        if subtitle:
            p2 = tf.add_paragraph()
            p2.text = subtitle
            p2.font.size = Pt(13)
            p2.font.color.rgb = TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE (Exact Reference Structure)
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1, DARK_NAVY)

    cat_box = slide1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(0.5))
    tf1 = cat_box.text_frame
    p = tf1.paragraphs[0]
    p.text = "ACADEMIC PROJECT PRESENTATION"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    title_box = slide1.shapes.add_textbox(Inches(0.8), Inches(2.1), Inches(11.7), Inches(1.6))
    tf_t = title_box.text_frame
    p_t = tf_t.paragraphs[0]
    p_t.text = "RENTZY: ALL-IN-ONE RENTAL MARKETPLACE"
    p_t.font.size = Pt(36)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE
    p_sub = tf_t.add_paragraph()
    p_sub.text = "Multi-Category P2P & B2C Rental Ecosystem with Escrow Trust & Verification"
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = ACCENT_BLUE
    p_sub.space_before = Pt(8)

    # Details Cards
    c1 = add_card(slide1, Inches(0.8), Inches(4.3), Inches(5.6), Inches(2.0))
    tb_c1 = slide1.shapes.add_textbox(Inches(1.1), Inches(4.5), Inches(5.0), Inches(1.6))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "PRESENTED BY"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf_c1.add_paragraph()
    p2.text = "Jay Harish P & Sukumar R"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(8)
    p3 = tf_c1.add_paragraph()
    p3.text = "Department of Computer Science & Engineering"
    p3.font.size = Pt(12)
    p3.font.color.rgb = TEXT_MUTED

    c2 = add_card(slide1, Inches(6.8), Inches(4.3), Inches(5.6), Inches(2.0))
    tb_c2 = slide1.shapes.add_textbox(Inches(7.1), Inches(4.5), Inches(5.0), Inches(1.6))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "PROJECT GUIDE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf_c2.add_paragraph()
    p2.text = "Mr. D. Rajaseker"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(8)
    p3 = tf_c2.add_paragraph()
    p3.text = "Assistant Professor / Project Coordinator"
    p3.font.size = Pt(12)
    p3.font.color.rgb = TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 2: CONTEXT & MARKET LANDSCAPE
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2, DARK_NAVY)
    add_header(slide2, "Context", "E-Commerce Ecosystem vs. Rental Economy", "The fundamental shift from single-buyer ownership to circular asset sharing")

    add_card(slide2, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2))
    tb_l = slide2.shapes.add_textbox(Inches(1.1), Inches(1.9), Inches(5.0), Inches(4.7))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    p = tf_l.paragraphs[0]
    p.text = "TRADITIONAL E-COMMERCE"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_AMBER
    items_l = [
        ("Linear Consumption", "Amazon, Flipkart, eBay push single-buyer ownership."),
        ("High Capital Lockup", "Users pay 100% upfront cost for items needed temporarily (e.g. DSLR, power drill, camping gear)."),
        ("Depreciating Idle Assets", "80% of personal equipment sits idle post-purchase, losing market value."),
        ("E-Waste & Inefficiency", "Disposable purchasing behavior leads to ecological waste and storage burden.")
    ]
    for h, b in items_l:
        p_h = tf_l.add_paragraph()
        p_h.text = f"• {h}"
        p_h.font.size = Pt(13)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_WHITE
        p_h.space_before = Pt(12)
        p_b = tf_l.add_paragraph()
        p_b.text = b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = TEXT_MUTED

    add_card(slide2, Inches(6.8), Inches(1.7), Inches(5.6), Inches(5.2))
    tb_r = slide2.shapes.add_textbox(Inches(7.1), Inches(1.9), Inches(5.0), Inches(4.7))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    p = tf_r.paragraphs[0]
    p.text = "THE RENTZY RENTAL PARADIGM"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    items_r = [
        ("Fractional Cost Access", "Access high-end equipment (cameras, tools, AV gear) for a fraction of retail price."),
        ("Asset Monetization", "Asset owners earn passive income by monetizing idle equipment with zero listing barriers."),
        ("Escrow-Protected Trust", "Automated security deposit lock & refund prevents theft and condition fraud."),
        ("Circular Sustainability", "Extends product lifecycles, reducing carbon footprint through community sharing.")
    ]
    for h, b in items_r:
        p_h = tf_r.add_paragraph()
        p_h.text = f"• {h}"
        p_h.font.size = Pt(13)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_WHITE
        p_h.space_before = Pt(12)
        p_b = tf_r.add_paragraph()
        p_b.text = b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 3: MECHANISM SHIFT
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3, DARK_NAVY)
    add_header(slide3, "Mechanism Shift", "Outright Purchase vs. Escrow-Backed Rental", "Re-engineering transactional friction into protected temporal access")

    col_w = Inches(3.6)
    spacing = Inches(0.4)

    add_card(slide3, Inches(0.8), Inches(1.8), col_w, Inches(5.0))
    tb1 = slide3.shapes.add_textbox(Inches(1.0), Inches(2.0), col_w - Inches(0.4), Inches(4.6))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "OUTRIGHT BUY / SELL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0xEF, 0x44, 0x44)
    p_sub = tf1.add_paragraph()
    p_sub.text = "Traditional Commercial Flow"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(14)

    pts1 = [
        "Permanent transfer of title and ownership",
        "100% upfront financial commitment",
        "Buyer absorbs total risk of obsolescence & depreciation",
        "Reselling incurs 40-70% liquidation loss",
        "No escrow protection post-delivery"
    ]
    for pt in pts1:
        p_item = tf1.add_paragraph()
        p_item.text = f"✕  {pt}"
        p_item.font.size = Pt(11)
        p_item.font.color.rgb = TEXT_MUTED
        p_item.space_before = Pt(8)

    add_card(slide3, Inches(0.8) + col_w + spacing, Inches(1.8), col_w, Inches(5.0))
    tb2 = slide3.shapes.add_textbox(Inches(1.0) + col_w + spacing, Inches(2.0), col_w - Inches(0.4), Inches(4.6))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "UNREGULATED P2P RENTAL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_AMBER
    p_sub = tf2.add_paragraph()
    p_sub.text = "Informal Classifieds (OLX/FB)"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(14)

    pts2 = [
        "Unverified counterparty identities",
        "Rampant item theft and non-return",
        "Zero objective proof of item condition at handover",
        "Unprotected cash deposits lead to customer disputes",
        "No formal dispute resolution mechanism"
    ]
    for pt in pts2:
        p_item = tf2.add_paragraph()
        p_item.text = f"⚠  {pt}"
        p_item.font.size = Pt(11)
        p_item.font.color.rgb = TEXT_MUTED
        p_item.space_before = Pt(8)

    add_card(slide3, Inches(0.8) + (col_w + spacing)*2, Inches(1.8), col_w, Inches(5.0), bg_color=RGBColor(0x1E, 0x33, 0x4D), border_color=ACCENT_CYAN)
    tb3 = slide3.shapes.add_textbox(Inches(1.0) + (col_w + spacing)*2, Inches(2.0), col_w - Inches(0.4), Inches(4.6))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "RENTZY ESCROW RENTAL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p_sub = tf3.add_paragraph()
    p_sub.text = "Verifiable Trust-First Protocol"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(14)

    pts3 = [
        "Automated Security Deposit Escrow Pool",
        "Dual-Step Condition Inspection with timestamped photos",
        "Government ID & Biometric KYC Verification",
        "Automated refund upon successful return verification",
        "Tri-party Admin Dispute Resolution Workspace"
    ]
    for pt in pts3:
        p_item = tf3.add_paragraph()
        p_item.text = f"✓  {pt}"
        p_item.font.size = Pt(11)
        p_item.font.color.rgb = TEXT_WHITE
        p_item.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 4: ECOSYSTEM SCOPE & MULTI-CATEGORY PORTFOLIO
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4, DARK_NAVY)
    add_header(slide4, "Ecosystem Scope", "Product Scope & Multi-Tier Category Catalog", "High-utility physical assets curated across personal and professional verticals")

    categories = [
        ("ELECTRONICS & AV", "4K Cameras, Drones, Projectors, Lenses, Lighting Kits", "High Demand / Deposit Tier 1"),
        ("MOBILITY & VEHICLES", "E-Bikes, Commuter Scooters, Mountain Bikes, Car Carriers", "GPS & ID Verified"),
        ("CONSTRUCTION & TOOLS", "Drills, Rotary Hammers, Tile Cutters, Pressure Washers", "Heavy Duty / Daily Rent"),
        ("EVENT & AUDIO-VISUAL", "DJ Consoles, PA Speakers, Smoke Machines, Stage Microphones", "Weekend / Peak Slots"),
        ("OUTDOOR & CAMPING", "4-Person Tents, Sleeping Bags, Trekking Backpacks, Stoves", "Packaged Bundles"),
        ("HOME & APPLIANCES", "Air Conditioners, Furniture, Deep Cleaning Vacuums", "Monthly Flexi-Rent")
    ]

    for idx, (cname, items, tag) in enumerate(categories):
        r = idx // 3
        c = idx % 3
        l = Inches(0.8) + c * Inches(4.0)
        t = Inches(1.8) + r * Inches(2.6)

        add_card(slide4, l, t, Inches(3.7), Inches(2.3))
        tb = slide4.shapes.add_textbox(l + Inches(0.2), t + Inches(0.2), Inches(3.3), Inches(1.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = cname
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN

        p_tag = tf.add_paragraph()
        p_tag.text = tag
        p_tag.font.size = Pt(9)
        p_tag.font.bold = True
        p_tag.font.color.rgb = TEXT_GREEN
        p_tag.space_after = Pt(6)

        p_it = tf.add_paragraph()
        p_it.text = items
        p_it.font.size = Pt(11)
        p_it.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 5: SYSTEM IMPLEMENTATION & TECHNOLOGY STACK
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5, DARK_NAVY)
    add_header(slide5, "System Implementation", "Multi-Tier Technology Architecture", "Robust, decoupled architecture designed for high throughput and security")

    tiers = [
        ("TIER 01: FRONTEND", "Client Interface & Experience", ACCENT_CYAN, [
            "Semantic HTML5 + Stitch Design System",
            "Responsive Vanilla JavaScript & Modern CSS3",
            "Role-Tailored Dashboards (Customer, Owner, Admin)",
            "Dynamic booking modal & precision time slot picker",
            "Client-side condition inspection photo capture"
        ]),
        ("TIER 02: BACKEND", "Application Engine & Services", ACCENT_BLUE, [
            "Python FastAPI asynchronous framework",
            "JWT Authentication & Session Management",
            "Comprehensive RESTful Endpoints (20+ routes)",
            "Escrow deposit calculation & refund engine",
            "Automated booking status lifecycle state-machine"
        ]),
        ("TIER 03: DATABASE", "Persistence & Document Store", RGBColor(0x38, 0xBD, 0xF8), [
            "MongoDB Relational/Document Storage (Atlas)",
            "Strict schema validation & collections",
            "Audit logs for handover and condition photos",
            "Escrow pool transactions ledger",
            "Dynamic date blocking & availability indices"
        ])
    ]

    for idx, (t_title, t_sub, color, bullet_list) in enumerate(tiers):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(slide5, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = slide5.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = t_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = color

        p_s = tf.add_paragraph()
        p_s.text = t_sub
        p_s.font.size = Pt(10)
        p_s.font.color.rgb = TEXT_MUTED
        p_s.space_after = Pt(14)

        for b in bullet_list:
            p_b = tf.add_paragraph()
            p_b.text = f"•  {b}"
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 6: HOSTING & DEPLOYMENT ARCHITECTURE
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6, DARK_NAVY)
    add_header(slide6, "Hosting Architecture", "Production Deployment & Infrastructure Pipeline", "Continuous Integration, low latency delivery, and high availability")

    deploy_tiers = [
        ("FRONTEND HOST", "Vercel / Global Edge CDN", ACCENT_CYAN, [
            "Global Edge Network caching",
            "Sub-millisecond asset delivery",
            "Zero-downtime atomic deployments via Git",
            "HTTPS/SSL auto-provisioned edge certificates",
            "Automated preview environments per pull request"
        ]),
        ("BACKEND SERVICE", "Render Cloud Container Service", ACCENT_BLUE, [
            "Containerized Python FastAPI runtime",
            "Automated build from repository triggers",
            "Environment secrets management (.env)",
            "Health-check endpoint monitoring",
            "Uvicorn async worker process scaling"
        ]),
        ("PERSISTENCE LAYER", "MongoDB Atlas Cloud Cluster", RGBColor(0x34, 0xD3, 0x99), [
            "Enterprise-grade cloud replica sets",
            "Automated daily snapshots and backup points",
            "IP access whitelisting & TLS 1.3 encryption",
            "Compound indexing on product categories and dates",
            "Zero single-point-of-failure storage"
        ])
    ]

    for idx, (t_title, t_sub, color, bullet_list) in enumerate(deploy_tiers):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(slide6, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = slide6.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = t_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = color

        p_s = tf.add_paragraph()
        p_s.text = t_sub
        p_s.font.size = Pt(10)
        p_s.font.color.rgb = TEXT_MUTED
        p_s.space_after = Pt(14)

        for b in bullet_list:
            p_b = tf.add_paragraph()
            p_b.text = f"✓  {b}"
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 7: CORE INNOVATION: DUAL-STEP CONDITION & ESCROW ENGINE
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7, DARK_NAVY)
    add_header(slide7, "Core Innovation", "Dual-Step Inspection & Escrow Pool Ledger", "Eliminating damage disputes and counterparty fraud through verifiable evidence")

    add_card(slide7, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1))
    tb_w = slide7.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.6))
    tf_w = tb_w.text_frame
    tf_w.word_wrap = True
    p = tf_w.paragraphs[0]
    p.text = "HANDOVER & RETURN PROTOCOL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    flow_steps = [
        ("Step 1: Booking & Deposit Escrow Lock", "User pays rental fee + security deposit. Deposit is isolated into an escrow pool ledger."),
        ("Step 2: Pre-Handover Condition Capture", "Owner & Renter photograph equipment condition, serial numbers, and functional status; OTP validated."),
        ("Step 3: Active Rental Lifecycle", "Real-time rental tracking with duration reminders and one-click extension requests."),
        ("Step 4: Return Inspection & Comparison", "Owner inspects return against initial baseline photos. If intact, 100% deposit is refunded automatically.")
    ]
    for s_title, s_desc in flow_steps:
        p_t = tf_w.add_paragraph()
        p_t.text = s_title
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE
        p_t.space_before = Pt(8)
        p_d = tf_w.add_paragraph()
        p_d.text = s_desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED

    add_card(slide7, Inches(6.8), Inches(1.8), Inches(5.6), Inches(5.1))
    tb_e = slide7.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.6))
    tf_e = tb_e.text_frame
    tf_e.word_wrap = True
    p = tf_e.paragraphs[0]
    p.text = "ESCROW FINANCIAL PROTECTION"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    escrow_points = [
        ("Zero Direct Owner Withholding", "Owners cannot arbitrarily retain deposits; funds remain platform-escrowed until mutually signed off."),
        ("Objective Photo Evidence Vault", "All inspection media is hashed and immutable, giving both parties verifiable evidence."),
        ("Tri-Party Dispute Arbitration", "In case of damage or late return, Admin workspace evaluates evidence and splits deposit equitably."),
        ("Instant Automated UPI Refunds", "Clean return triggers automated webhook payout back to renter's source account within seconds.")
    ]
    for e_title, e_desc in escrow_points:
        p_t = tf_e.add_paragraph()
        p_t.text = e_title
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE
        p_t.space_before = Pt(8)
        p_d = tf_e.add_paragraph()
        p_d.text = e_desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 8: MONETIZATION & PLATFORM BUSINESS MODEL
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8, DARK_NAVY)
    add_header(slide8, "Monetization Model", "Sustainable Multi-Stream Revenue Engine", "Aligned incentives: Low friction for users, diversified ecosystem income")

    rev_streams = [
        ("COMMISSION ON RENTALS", "5% - 10% platform service fee deducted from owner payout upon successful booking completion.", "Core Platform Take-Rate"),
        ("DAMAGE PROTECTION WAIVER", "Optional micro-insurance tier (₹99 - ₹299) protecting renters against minor accidental wear.", "Value-Add Protection"),
        ("FEATURED LISTINGS & ADS", "Promoted placement on search results and category headers for professional rental fleets.", "Owner Monetization"),
        ("LOGISTICS & DELIVERY TIE-UPS", "Affiliate revenue and delivery margins partnered with local courier and hyper-local fleets.", "Logistics Commission"),
        ("VERIFIED INSPECTION SERVICES", "Premium physical verification and certification badge for high-value industrial equipment.", "B2B Assurance Tier"),
        ("ENTERPRISE FLEET SAAS", "Subscription tier for commercial equipment vendors offering inventory API and ERP integration.", "B2B SaaS Revenue")
    ]

    for idx, (rname, desc, tag) in enumerate(rev_streams):
        r = idx // 3
        c = idx % 3
        l = Inches(0.8) + c * Inches(4.0)
        t = Inches(1.8) + r * Inches(2.6)

        add_card(slide8, l, t, Inches(3.7), Inches(2.3))
        tb = slide8.shapes.add_textbox(l + Inches(0.2), t + Inches(0.2), Inches(3.3), Inches(1.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = rname
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN

        p_tag = tf.add_paragraph()
        p_tag.text = tag
        p_tag.font.size = Pt(9)
        p_tag.font.bold = True
        p_tag.font.color.rgb = TEXT_GREEN
        p_tag.space_after = Pt(4)

        p_it = tf.add_paragraph()
        p_it.text = desc
        p_it.font.size = Pt(10.5)
        p_it.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 9: STRATEGIC MATRIX (Advantages, Limitations, Overcome)
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide9, DARK_NAVY)
    add_header(slide9, "Strategic Matrix", "Evaluation & Risk Mitigation Framework", "Systematic analysis of advantages, inherent operational hurdles, and engineering mitigations")

    matrix_cols = [
        ("ADVANTAGES", TEXT_GREEN, [
            "Affordable asset access without purchase",
            "High passive monetization for owners",
            "Cross-category all-in-one experience",
            "Automated escrow guarantees trust",
            "Promotes sustainable circular economy"
        ]),
        ("LIMITATIONS", TEXT_AMBER, [
            "Risk of equipment damage or loss",
            "Logistics and physical pickup friction",
            "Potential for identity fraud & fake listings",
            "Security deposit lock ties customer liquidity",
            "Initial two-sided network liquidity hurdle"
        ]),
        ("OVERCOME MITIGATION", ACCENT_CYAN, [
            "Dual-Step Condition photo inspection",
            "Partnered hyper-local pickup/drop points",
            "Mandatory KYC + Admin Product Verification",
            "UPI pre-authorization holds without deduction",
            "Focus on high-density campus & city clusters"
        ])
    ]

    for idx, (col_title, col_color, points) in enumerate(matrix_cols):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(slide9, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = slide9.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = col_title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col_color
        p.space_after = Pt(16)

        for pt in points:
            p_b = tf.add_paragraph()
            p_b.text = f"•  {pt}"
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 10: USER INTERFACE & PROTOTYPE SHOWCASE (WITH EMBEDDED SCREENSHOTS)
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide10, DARK_NAVY)
    add_header(slide10, "Prototype Showcase", "Implemented Application Screens & User Experience", "Functional user workflows from customer booking to owner operations and admin security")

    ui_cards = [
        ("stitch-screens/02-marketplace-landing-page.png", "MARKETPLACE DISCOVERY", "Faceted search & multi-category listings"),
        ("stitch-screens/03-product-details-booking-escrow.png", "PRODUCT DETAILS & ESCROW", "Transparent deposit policy & availability"),
        ("stitch-screens/04-dual-step-condition-inspection-handover.html.png" if os.path.exists("stitch-screens/04-dual-step-condition-inspection-handover.png") else "stitch-screens/04-dual-step-condition-inspection-handover.png", "DUAL-STEP INSPECTION", "Timestamped condition photo logging"),
        ("stitch-screens/10-admin-tri-party-dispute-resolution-workspace.png", "ADMIN DISPUTE WORKSPACE", "Tri-party arbitration & deposit disbursal")
    ]

    card_w = Inches(2.75)
    card_gap = Inches(0.24)
    start_l = Inches(0.8)

    for idx, (img_path, caption_title, caption_sub) in enumerate(ui_cards):
        cl = start_l + idx * (card_w + card_gap)
        add_card(slide10, cl, Inches(1.8), card_w, Inches(5.1))
        
        # Add screenshot if exists
        if os.path.exists(img_path):
            try:
                slide10.shapes.add_picture(img_path, cl + Inches(0.12), Inches(1.95), width=card_w - Inches(0.24), height=Inches(3.4))
            except Exception as e:
                pass

        # Text below image
        tb_ui = slide10.shapes.add_textbox(cl + Inches(0.12), Inches(5.45), card_w - Inches(0.24), Inches(1.3))
        tf_ui = tb_ui.text_frame
        tf_ui.word_wrap = True
        tf_ui.margin_left = tf_ui.margin_right = tf_ui.margin_top = tf_ui.margin_bottom = 0
        p_c = tf_ui.paragraphs[0]
        p_c.text = caption_title
        p_c.font.size = Pt(11)
        p_c.font.bold = True
        p_c.font.color.rgb = ACCENT_CYAN

        p_s = tf_ui.add_paragraph()
        p_s.text = caption_sub
        p_s.font.size = Pt(9.5)
        p_s.font.color.rgb = TEXT_WHITE
        p_s.space_before = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 11: CONCLUSION & FUTURE ROADMAP
    # -------------------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide11, DARK_NAVY)
    add_header(slide11, "Future Roadmap", "Scaling Horizons & System Evolution", "Milestones for expanding the rental ecosystem beyond MVP")

    milestones = [
        ("PHASE 1: MVP DEPLOYMENT (CURRENT)", [
            "Core P2P & B2C rental lifecycle functional",
            "Role-based access (Customer, Owner, Admin)",
            "Mock OTP verification & UPI payment intent",
            "Handover & return condition logging"
        ]),
        ("PHASE 2: PRODUCTION HARDENING", [
            "Production payment gateway integration (Razorpay/Stripe)",
            "Live Aadhaar/Govt ID verification via DigiLocker API",
            "Automated image recognition for condition assessment",
            "SMS & WhatsApp notification triggers"
        ]),
        ("PHASE 3: ENTERPRISE ECOSYSTEM", [
            "B2B Equipment fleet management portal",
            "Hyper-local locker hubs & partner depot pickup",
            "Integrated transit insurance underwritten by partners",
            "AI dynamic demand-based pricing suggestions"
        ])
    ]

    for idx, (m_title, m_points) in enumerate(milestones):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(slide11, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = slide11.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = m_title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        p.space_after = Pt(14)

        for pt in m_points:
            p_b = tf.add_paragraph()
            p_b.text = f"•  {pt}"
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 12: THANK YOU
    # -------------------------------------------------------------
    slide12 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide12, DARK_NAVY)

    tb_ty = slide12.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(1.0))
    tf_ty = tb_ty.text_frame
    p_ty = tf_ty.paragraphs[0]
    p_ty.text = "THANK YOU"
    p_ty.font.size = Pt(40)
    p_ty.font.bold = True
    p_ty.font.color.rgb = TEXT_WHITE

    add_card(slide12, Inches(0.8), Inches(2.6), Inches(11.7), Inches(2.2), bg_color=CARD_BG, border_color=ACCENT_CYAN)
    tb_g = slide12.shapes.add_textbox(Inches(1.2), Inches(2.8), Inches(11.0), Inches(1.8))
    tf_g = tb_g.text_frame
    tf_g.word_wrap = True

    p = tf_g.paragraphs[0]
    p.text = "SPECIAL THANKS TO OUR GUIDE"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p2 = tf_g.add_paragraph()
    p2.text = "Mr. D. Rajaseker"
    p2.font.size = Pt(24)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(6)

    p3 = tf_g.add_paragraph()
    p3.text = "For invaluable mentorship, constant direction, and encouragement throughout the project development."
    p3.font.size = Pt(13)
    p3.font.color.rgb = TEXT_MUTED
    p3.space_before = Pt(4)

    add_card(slide12, Inches(0.8), Inches(5.1), Inches(11.7), Inches(1.6))
    tb_a = slide12.shapes.add_textbox(Inches(1.2), Inches(5.3), Inches(11.0), Inches(1.2))
    tf_a = tb_a.text_frame
    tf_a.word_wrap = True

    p = tf_a.paragraphs[0]
    p.text = "Faculty & Staff • Friends • Supporters"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE

    p2 = tf_a.add_paragraph()
    p2.text = "Deeply grateful to everyone who helped bring the Rentzy Marketplace platform to life."
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(4)

    output_pptx = "Rentzy_Academic_Project_Presentation.pptx"
    prs.save(output_pptx)
    print(f"Enhanced presentation saved successfully as '{output_pptx}'")

if __name__ == "__main__":
    create_enhanced_deck()
