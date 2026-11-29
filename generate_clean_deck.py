import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Exact Reference Palette
    BG_DARK = RGBColor(0x11, 0x18, 0x27)       # #111827 Dark Slate / Navy
    CARD_BG = RGBColor(0x1F, 0x29, 0x37)       # #1F2937 Card Fill
    CARD_BORDER = RGBColor(0x37, 0x41, 0x51)   # #374151 Subtle Border
    CYAN_ACCENT = RGBColor(0x00, 0xC4, 0xCC)   # #00C4CC Category / Highlights
    BLUE_ACCENT = RGBColor(0x02, 0x84, 0xC7)   # #0284C7 Secondary Accent
    TEXT_WHITE = RGBColor(0xF9, 0xFA, 0xFB)    # #F9FAFB Crisp Title
    TEXT_MUTED = RGBColor(0x9C, 0xA3, 0xAF)    # #9CA3AF Body / Subtitles
    GREEN_ACC = RGBColor(0x10, 0xB9, 0x81)     # #10B981 Advantages / Check
    AMBER_ACC = RGBColor(0xF5, 0x9E, 0x0B)     # #F59E0B Limitations

    def set_bg(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = BG_DARK

    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1.2)
        else:
            shape.line.fill.background()
        return shape

    def add_header(slide, tag, title, subtitle=None):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.7), Inches(1.1))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = tag.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = CYAN_ACCENT
        p0.space_after = Pt(3)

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

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Identical to Slide 1 of Reference)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1)

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.7), Inches(0.5))
    tf1 = tb1.text_frame
    p = tf1.paragraphs[0]
    p.text = "ACADEMIC PROJECT PRESENTATION"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT

    tb_t = s1.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.7), Inches(1.6))
    tf_t = tb_t.text_frame
    p_t = tf_t.paragraphs[0]
    p_t.text = "RENTZY"
    p_t.font.size = Pt(44)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE

    p_sub = tf_t.add_paragraph()
    p_sub.text = "All-in-One Multi-Category Rental Marketplace with Escrow Trust"
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = BLUE_ACCENT
    p_sub.space_before = Pt(6)

    # Card Left: Presented By
    add_card(s1, Inches(0.8), Inches(4.3), Inches(5.6), Inches(2.2))
    tb_c1 = s1.shapes.add_textbox(Inches(1.1), Inches(4.6), Inches(5.0), Inches(1.6))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "PRESENTED BY"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf_c1.add_paragraph()
    p2.text = "Jay Harish P & Sukumar R"
    p2.font.size = Pt(20)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(8)
    p3 = tf_c1.add_paragraph()
    p3.text = "Department of Computer Science & Engineering"
    p3.font.size = Pt(12)
    p3.font.color.rgb = TEXT_MUTED

    # Card Right: Project Guide
    add_card(s1, Inches(6.8), Inches(4.3), Inches(5.6), Inches(2.2))
    tb_c2 = s1.shapes.add_textbox(Inches(7.1), Inches(4.6), Inches(5.0), Inches(1.6))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "PROJECT GUIDE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf_c2.add_paragraph()
    p2.text = "Mr. D. Rajaseker"
    p2.font.size = Pt(20)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(8)
    p3 = tf_c2.add_paragraph()
    p3.text = "Assistant Professor / Faculty Mentor"
    p3.font.size = Pt(12)
    p3.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 2: CONTEXT (Identical to Slide 2 of Reference: Amazon/Flipkart vs Rentzy)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header(s2, "Context", "E-Commerce Ecosystem", "Rentzy: An All-in-One Rental Platform")

    # Left: Traditional E-Commerce Brands
    add_card(s2, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    tb_l = s2.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.6))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    p = tf_l.paragraphs[0]
    p.text = "TRADITIONAL E-COMMERCE"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = AMBER_ACC

    brands = [
        ("Amazon", "Global retail & electronics purchase"),
        ("Flipkart", "Consumer goods & appliances retail"),
        ("Meesho", "Social commerce & apparel sales"),
        ("eBay", "Secondary second-hand product trade")
    ]
    for bname, bdesc in brands:
        p_b = tf_l.add_paragraph()
        p_b.text = f"• {bname}"
        p_b.font.size = Pt(14)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_WHITE
        p_b.space_before = Pt(12)
        p_d = tf_l.add_paragraph()
        p_d.text = bdesc
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_MUTED

    # Right: Rentzy Rental Shift
    add_card(s2, Inches(6.8), Inches(1.8), Inches(5.6), Inches(5.0), border_color=CYAN_ACCENT)
    tb_r = s2.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.6))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    p = tf_r.paragraphs[0]
    p.text = "RENTZY RENTAL PLATFORM"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT

    rent_points = [
        ("Fractional Cost", "Pay only for temporary usage instead of 100% upfront retail purchase."),
        ("Multi-Category Access", "One single platform for cameras, mobility, tools, camping, and appliances."),
        ("Asset Monetization", "Enables owners to convert idle physical equipment into recurring passive income."),
        ("Zero Waste & Circularity", "Drives asset sharing, reducing electronic waste and storage burden.")
    ]
    for rtitle, rdesc in rent_points:
        p_t = tf_r.add_paragraph()
        p_t.text = f"✓ {rtitle}"
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE
        p_t.space_before = Pt(12)
        p_d = tf_r.add_paragraph()
        p_d.text = rdesc
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 3: MECHANISM SHIFT (Identical to Slide 3: Sell/Buy vs Rentzy Escrow)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header(s3, "Mechanism Shift", "Outright Purchase vs. Escrow Rental", "User A (Owner) ⇄ User B (Renter)")

    col_w = Inches(3.6)
    gap = Inches(0.4)

    # 1. Outright Purchase
    add_card(s3, Inches(0.8), Inches(1.8), col_w, Inches(5.0))
    tb_m1 = s3.shapes.add_textbox(Inches(1.0), Inches(2.0), col_w - Inches(0.4), Inches(4.6))
    tf_m1 = tb_m1.text_frame
    tf_m1.word_wrap = True
    p = tf_m1.paragraphs[0]
    p.text = "SELL / BUY MODEL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0xEF, 0x44, 0x44)
    p_sub = tf_m1.add_paragraph()
    p_sub.text = "Traditional Retail Transfer"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(14)

    pts1 = [
        "Permanent transfer of asset ownership",
        "Full upfront price barrier for user",
        "Buyer absorbs post-purchase depreciation",
        "Zero post-sale condition guarantee",
        "Infrequent high-cost transaction"
    ]
    for pt in pts1:
        p_i = tf_m1.add_paragraph()
        p_i.text = f"✕ {pt}"
        p_i.font.size = Pt(11.5)
        p_i.font.color.rgb = TEXT_MUTED
        p_i.space_before = Pt(10)

    # 2. Unregulated Classifieds
    add_card(s3, Inches(0.8) + col_w + gap, Inches(1.8), col_w, Inches(5.0))
    tb_m2 = s3.shapes.add_textbox(Inches(1.0) + col_w + gap, Inches(2.0), col_w - Inches(0.4), Inches(4.6))
    tf_m2 = tb_m2.text_frame
    tf_m2.word_wrap = True
    p = tf_m2.paragraphs[0]
    p.text = "INFORMAL CLASSIFIEDS"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = AMBER_ACC
    p_sub = tf_m2.add_paragraph()
    p_sub.text = "Unregulated P2P Rental"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(14)

    pts2 = [
        "Unverified counterparty identities",
        "Rampant equipment theft and non-return",
        "Unprotected cash deposits held by owner",
        "Disputes over pre-existing damage",
        "Zero formal legal or escrow protection"
    ]
    for pt in pts2:
        p_i = tf_m2.add_paragraph()
        p_i.text = f"⚠ {pt}"
        p_i.font.size = Pt(11.5)
        p_i.font.color.rgb = TEXT_MUTED
        p_i.space_before = Pt(10)

    # 3. Rentzy Escrow Rental
    add_card(s3, Inches(0.8) + (col_w + gap)*2, Inches(1.8), col_w, Inches(5.0), border_color=CYAN_ACCENT)
    tb_m3 = s3.shapes.add_textbox(Inches(1.0) + (col_w + gap)*2, Inches(2.0), col_w - Inches(0.4), Inches(4.6))
    tf_m3 = tb_m3.text_frame
    tf_m3.word_wrap = True
    p = tf_m3.paragraphs[0]
    p.text = "RENTZY ESCROW RENTAL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p_sub = tf_m3.add_paragraph()
    p_sub.text = "Direct Value-for-Value Exchange"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(14)

    pts3 = [
        "No currency intermediary in trust: Escrow pool",
        "Dual-step condition photo inspection",
        "Mandatory government ID KYC verification",
        "Automated deposit refund on return",
        "Zero monetary transaction friction"
    ]
    for pt in pts3:
        p_i = tf_m3.add_paragraph()
        p_i.text = f"✓ {pt}"
        p_i.font.size = Pt(11.5)
        p_i.font.color.rgb = TEXT_WHITE
        p_i.space_before = Pt(10)

    # =========================================================================
    # SLIDE 4: ECOSYSTEM SCOPE (Identical to Slide 4 of Reference: 6 Categories)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header(s4, "Ecosystem Scope", "Core Components & Exchange", "Physical Product, Digital Asset & Equipment Verticals")

    categories = [
        ("PHYSICAL PRODUCT", "Bicycle & Commuter Mobility", "Asset Rental Vertical"),
        ("CREATIVE ASSET", "4K DSLR Camera & Video Gear", "High-Value Escrow Tier"),
        ("TECHNICAL TOOL", "Heavy Power Drill & Hardware", "Daily / Weekly Access"),
        ("OUTDOOR PACKAGE", "4-Person Tent & Camping Kit", "Curated Bundled Kit"),
        ("MOBILITY ASSET", "E-Bike & Motorbike", "GPS & ID Verified"),
        ("TECH SUITE", "Laptop & Work PC Station", "Enterprise Flexi-Rent")
    ]

    for idx, (cname, items, tag) in enumerate(categories):
        r = idx // 3
        c = idx % 3
        l = Inches(0.8) + c * Inches(4.0)
        t = Inches(1.8) + r * Inches(2.6)

        add_card(s4, l, t, Inches(3.7), Inches(2.3))
        tb = s4.shapes.add_textbox(l + Inches(0.2), t + Inches(0.25), Inches(3.3), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = cname
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = CYAN_ACCENT

        p_tag = tf.add_paragraph()
        p_tag.text = tag
        p_tag.font.size = Pt(9.5)
        p_tag.font.bold = True
        p_tag.font.color.rgb = GREEN_ACC
        p_tag.space_after = Pt(6)

        p_it = tf.add_paragraph()
        p_it.text = items
        p_it.font.size = Pt(12)
        p_it.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 5: SYSTEM IMPLEMENTATION (Identical to Slide 5: Tier 01, Tier 02, Tier 03)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header(s5, "System Implementation", "Technology Stack", "Decoupled 3-Tier Web Architecture")

    tiers = [
        ("TIER 01: FRONTEND", "Client Interface", CYAN_ACCENT, [
            "HTML5 semantic layout structure",
            "CSS3 responsive mobile-ready styling",
            "JavaScript client interaction & dynamic modals",
            "Stitch UI component design system",
            "Client-side photo capture for inspection"
        ]),
        ("TIER 02: BACKEND", "API & Logic Engine", BLUE_ACCENT, [
            "Python FastAPI asynchronous framework",
            "RESTful routing (Products, Bookings, Auth)",
            "JWT session security & mock OTP logic",
            "Escrow deposit calculation & refund engine",
            "Booking availability calendar validation"
        ]),
        ("TIER 03: DATABASE", "Persistence Store", RGBColor(0x38, 0xBD, 0xF8), [
            "MongoDB document database",
            "Collections for Users, Products, Bookings",
            "Handover condition & inspection photo audit log",
            "Escrow pool transactions ledger",
            "Flexible schema for multi-category attributes"
        ])
    ]

    for idx, (t_title, t_sub, color, bullet_list) in enumerate(tiers):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(s5, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = s5.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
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
            p_b.text = f"• {b}"
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(8)

    # =========================================================================
    # SLIDE 6: HOSTING ARCHITECTURE (Identical to Slide 6: Vercel, Render, Database)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header(s6, "Hosting Architecture", "Deployment Flow", "Global Edge CDN, Cloud Web Service & Relational/Document Storage")

    deploy_tiers = [
        ("FRONTEND HOST", "Vercel / Global Edge CDN", CYAN_ACCENT, [
            "Global Edge Network caching",
            "Instant sub-second asset delivery",
            "Automatic Git deployment pipeline",
            "Automated SSL/TLS edge certificates",
            "Zero server maintenance overhead"
        ]),
        ("BACKEND SERVICE", "Render Cloud Container", BLUE_ACCENT, [
            "Python FastAPI container service",
            "Automated repository build & deploy triggers",
            "Environment configuration secrets (.env)",
            "Integrated health checks & logging",
            "Uvicorn async worker process scaling"
        ]),
        ("PERSISTENCE LAYER", "MongoDB Atlas Managed Storage", GREEN_ACC, [
            "Managed cloud replica set",
            "Automated continuous database backups",
            "Encrypted network access & IP whitelisting",
            "High availability & automatic failover",
            "High read/write throughput for listings"
        ])
    ]

    for idx, (t_title, t_sub, color, bullet_list) in enumerate(deploy_tiers):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(s6, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = s6.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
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
            p_b.text = f"✓ {b}"
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(8)

    # =========================================================================
    # SLIDE 7: MONETIZATION MODEL (Identical to Slide 7 of Reference)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header(s7, "Monetization Model", "External Ecosystem Revenue", "No direct swap fee on end users • Commission & Affiliate Flow")

    rev_streams = [
        ("TRANSPORT & LOGISTICS", "Delivery partner commission and fleet routing logistics fee.", "Fleet Logistics"),
        ("PACKING & PROTECTION", "Specialized protective packaging supplies & hard cases.", "Custom Packing"),
        ("LAST-MILE DELIVERY", "On-demand hyper-local courier delivery margin.", "Last-Mile Delivery"),
        ("LOCAL SERVICES", "Equipment pre-testing, cleaning, and technical inspection.", "Local Services"),
        ("EXTERNAL SERVICES", "Escrow security deposit insurance & warranty fees.", "Escrow & Warranty"),
        ("BUSINESS PARTNERS", "Sponsor placements and brand tie-ups for gear showcases.", "Sponsor Integrations")
    ]

    for idx, (rname, desc, tag) in enumerate(rev_streams):
        r = idx // 3
        c = idx % 3
        l = Inches(0.8) + c * Inches(4.0)
        t = Inches(1.8) + r * Inches(2.6)

        add_card(s7, l, t, Inches(3.7), Inches(2.3))
        tb = s7.shapes.add_textbox(l + Inches(0.2), t + Inches(0.25), Inches(3.3), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = rname
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = CYAN_ACCENT

        p_tag = tf.add_paragraph()
        p_tag.text = tag
        p_tag.font.size = Pt(9.5)
        p_tag.font.bold = True
        p_tag.font.color.rgb = GREEN_ACC
        p_tag.space_after = Pt(4)

        p_it = tf.add_paragraph()
        p_it.text = desc
        p_it.font.size = Pt(11)
        p_it.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 8: STRATEGIC MATRIX (Identical to Slide 8 of Reference)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header(s8, "Strategic Matrix", "Evaluation & Mitigation", "Advantages, Limitations & Overcome Strategies")

    matrix_cols = [
        ("ADVANTAGES", GREEN_ACC, [
            "Cashless exchange of asset value",
            "High product & equipment utilization",
            "Skill & asset monetization for owners",
            "Community trust & team building",
            "Reduced consumer expenditure"
        ]),
        ("LIMITATIONS", AMBER_ACC, [
            "Transport & shipping cost friction",
            "Packing & fragile handling logistics",
            "User trust & fear of item theft",
            "Matching suitable swaps and dates",
            "Damage disputes during rental"
        ]),
        ("OVERCOME MITIGATION", CYAN_ACCENT, [
            "External logistics & courier partnerships",
            "Service collaborations for packaging",
            "Government ID & biometric KYC verification",
            "Better matching & availability engine",
            "Dual-step condition photo inspection"
        ])
    ]

    for idx, (col_title, col_color, points) in enumerate(matrix_cols):
        l = Inches(0.8) + idx * Inches(4.0)
        add_card(s8, l, Inches(1.8), Inches(3.7), Inches(5.1))
        tb = s8.shapes.add_textbox(l + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.7))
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
            p_b.text = f"• {pt}"
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = TEXT_WHITE
            p_b.space_before = Pt(10)

    # =========================================================================
    # SLIDE 9: THANK YOU (Identical to Slide 9 of Reference)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_bg(s9)

    tb_ty = s9.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(1.0))
    tf_ty = tb_ty.text_frame
    p_ty = tf_ty.paragraphs[0]
    p_ty.text = "THANK YOU"
    p_ty.font.size = Pt(40)
    p_ty.font.bold = True
    p_ty.font.color.rgb = TEXT_WHITE

    add_card(s9, Inches(0.8), Inches(2.6), Inches(11.7), Inches(2.2), border_color=CYAN_ACCENT)
    tb_g = s9.shapes.add_textbox(Inches(1.2), Inches(2.8), Inches(11.0), Inches(1.8))
    tf_g = tb_g.text_frame
    tf_g.word_wrap = True

    p = tf_g.paragraphs[0]
    p.text = "SPECIAL THANKS TO OUR GUIDE"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT

    p2 = tf_g.add_paragraph()
    p2.text = "Mr. D. Rajaseker"
    p2.font.size = Pt(24)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(6)

    p3 = tf_g.add_paragraph()
    p3.text = "For invaluable mentorship, constant direction, and encouragement."
    p3.font.size = Pt(13)
    p3.font.color.rgb = TEXT_MUTED
    p3.space_before = Pt(4)

    add_card(s9, Inches(0.8), Inches(5.1), Inches(11.7), Inches(1.6))
    tb_a = s9.shapes.add_textbox(Inches(1.2), Inches(5.3), Inches(11.0), Inches(1.2))
    tf_a = tb_a.text_frame
    tf_a.word_wrap = True

    p = tf_a.paragraphs[0]
    p.text = "Faculty & Staff • Friends • Supporters"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE

    p2 = tf_a.add_paragraph()
    p2.text = "Deeply grateful to everyone who helped bring Rentzy to life."
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(4)

    output_pptx = "Rentzy_Presentation_Clean.pptx"
    prs.save(output_pptx)
    print(f"Clean presentation saved successfully as '{output_pptx}'")

if __name__ == "__main__":
    build_presentation()
