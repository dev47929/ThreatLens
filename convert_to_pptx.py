import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Colors
C_DARK = RGBColor(13, 13, 15)       # #0d0d0f (Asphalt)
C_DARK2 = RGBColor(20, 20, 23)      # #141417 (Asphalt-2)
C_YELLOW = RGBColor(255, 212, 0)    # #ffd400 (Sign Yellow)
C_BONE = RGBColor(242, 239, 230)    # #f2efe6 (Bone White)
C_MUTED = RGBColor(143, 140, 130)   # #8f8c82 (Muted Gray)
C_DANGER = RGBColor(232, 69, 44)    # #e8452c (Danger Red)
C_LINE = RGBColor(45, 45, 50)

def set_bg(slide, color):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def add_header(slide, kicker_text, title_text, is_light=False, ghost_num=""):
    # Ghost number
    if ghost_num:
        tb_g = slide.shapes.add_textbox(Inches(9.5), Inches(2.8), Inches(4), Inches(4.5))
        p_g = tb_g.text_frame.paragraphs[0]
        p_g.text = ghost_num
        p_g.font.name = 'Impact'
        p_g.font.size = Pt(220)
        p_g.font.bold = True
        p_g.font.color.rgb = RGBColor(230, 190, 0) if is_light else RGBColor(25, 25, 30)
        p_g.alignment = PP_ALIGN.RIGHT

    # Kicker
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.5), Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"—  {kicker_text.upper()}"
    p.font.name = 'Consolas'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_DARK if is_light else C_YELLOW

    # Title
    tb2 = slide.shapes.add_textbox(Inches(0.8), Inches(0.95), Inches(11.5), Inches(1.1))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = title_text.upper()
    p2.font.name = 'Impact'
    p2.font.size = Pt(40)
    p2.font.color.rgb = C_DARK if is_light else C_BONE

def add_card(slide, left, top, width, height, title, body, idx="", is_light=False, border_color=None):
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(245, 205, 0) if is_light else C_DARK2
    card.line.color.rgb = (RGBColor(200, 160, 0) if is_light else (border_color or C_LINE))
    card.line.width = Pt(1.5)

    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.25)
    tf.margin_right = Inches(0.25)
    tf.margin_top = Inches(0.2)
    tf.margin_bottom = Inches(0.2)

    if idx:
        p0 = tf.paragraphs[0]
        p0.text = idx
        p0.font.name = 'Consolas'
        p0.font.size = Pt(9)
        p0.font.bold = True
        p0.font.color.rgb = C_DARK if is_light else C_YELLOW
        p1 = tf.add_paragraph()
    else:
        p1 = tf.paragraphs[0]

    p1.text = title.upper()
    p1.font.name = 'Impact'
    p1.font.size = Pt(18)
    p1.font.color.rgb = C_DARK if is_light else C_BONE
    p1.space_before = Pt(4)
    p1.space_after = Pt(6)

    p2 = tf.add_paragraph()
    p2.text = body
    p2.font.name = 'Calibri'
    p2.font.size = Pt(13)
    p2.font.color.rgb = RGBColor(50, 50, 50) if is_light else C_MUTED
    return card

# ---------------- SLIDE 1: Problem ----------------
s1 = prs.slides.add_slide(blank_layout)
set_bg(s1, C_DARK)
add_header(s1, "The Problem · ShareDrive", "", ghost_num="01")

tb_hero = s1.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(6.5), Inches(4.5))
tf_hero = tb_hero.text_frame
tf_hero.word_wrap = True

p = tf_hero.paragraphs[0]
p.text = "ONE TRIP."
p.font.name = 'Impact'
p.font.size = Pt(56)
p.font.color.rgb = C_BONE

p2 = tf_hero.add_paragraph()
p2.text = "TWO HASSLES."
p2.font.name = 'Impact'
p2.font.size = Pt(56)
p2.font.color.rgb = C_DANGER

p3 = tf_hero.add_paragraph()
p3.text = "ZERO COORDINATION."
p3.font.name = 'Impact'
p3.font.size = Pt(56)
p3.font.color.rgb = C_YELLOW

# Painbox
painbox = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.5), Inches(2.1), Inches(5.0), Inches(3.6))
painbox.fill.solid()
painbox.fill.fore_color.rgb = C_DARK2
painbox.line.color.rgb = C_YELLOW
painbox.line.width = Pt(2.5)

tf_p = painbox.text_frame
tf_p.word_wrap = True
tf_p.margin_left = Inches(0.35)
tf_p.margin_right = Inches(0.35)
tf_p.margin_top = Inches(0.4)

pts = [
    "Short-trip travelers must find a vehicle and parking separately — in unrelated apps.",
    "Most private vehicles & parking (driveways, garages, society slots) sit idle all day.",
    "No bridge connects the idlers to the needy."
]
for i, pt in enumerate(pts):
    p = tf_p.paragraphs[0] if i == 0 else tf_p.add_paragraph()
    p.text = f"—  {pt}"
    p.font.name = 'Calibri'
    p.font.size = Pt(14)
    p.font.color.rgb = C_BONE
    p.space_after = Pt(14)

# ---------------- SLIDE 2: Who ----------------
s2 = prs.slides.add_slide(blank_layout)
set_bg(s2, C_DARK)
add_header(s2, "Who Faces It", "Four people, stuck at the same curb", ghost_num="02")

personas = [
    ("01", "The Traveler", "Needs a vehicle for a few hours — no car, no bike, and no idea where to park it."),
    ("02", "The Vehicle Owner", "A car or bike sitting idle most of the day, earning nothing."),
    ("03", "The Parking Host", "An empty driveway, garage, or society slot with no way to list it."),
    ("04", "The Society (RWA)", "Managing visitor and unused parking by hand — registers, guards, phone calls.")
]
coords2 = [(Inches(0.8), Inches(2.2)), (Inches(6.8), Inches(2.2)), (Inches(0.8), Inches(4.6)), (Inches(6.8), Inches(4.6))]
for (idx, title, desc), (l, t) in zip(personas, coords2):
    add_card(s2, l, t, Inches(5.7), Inches(2.0), title, desc, idx=f"PERSONA / {idx}")

# ---------------- SLIDE 3: Where (Light) ----------------
s3 = prs.slides.add_slide(blank_layout)
set_bg(s3, C_YELLOW)
add_header(s3, "Where It Happens", "High-demand zones, hard-to-park places", is_light=True, ghost_num="03")

tags = ["CITIES & TOWNS", "HOSPITALS", "RAILWAY STATIONS", "OFFICES", "COLLEGES"]
t_left = Inches(0.8)
for i, tag in enumerate(tags):
    is_fill = (i in [1, 3])
    t_box = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, t_left, Inches(2.8), Inches(2.2), Inches(1.0))
    t_box.fill.solid()
    t_box.fill.fore_color.rgb = C_DARK if is_fill else C_YELLOW
    t_box.line.color.rgb = C_DARK
    t_box.line.width = Pt(2.5)
    tf = t_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = tag
    p.font.name = 'Impact'
    p.font.size = Pt(17)
    p.font.color.rgb = C_YELLOW if is_fill else C_DARK
    p.alignment = PP_ALIGN.CENTER
    t_left += Inches(2.4)

sub3 = s3.shapes.add_textbox(Inches(0.8), Inches(4.4), Inches(10.5), Inches(1.8))
tf_sub3 = sub3.text_frame
tf_sub3.word_wrap = True
p = tf_sub3.paragraphs[0]
p.text = "Wherever short-term vehicle demand runs high and parking is scarce, the two-sided gap is widest — that's where ShareDrive starts."
p.font.name = 'Calibri'
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = RGBColor(30, 30, 30)

# ---------------- SLIDE 4: Current Solutions ----------------
s4 = prs.slides.add_slide(blank_layout)
set_bg(s4, C_DARK)
add_header(s4, "Current Solutions & Their Limits", "Everything stops halfway", ghost_num="04")

limits = [
    ("Rental Apps", "Bounce, Zoomcar & co. handle only the vehicle. Parking? Not their problem."),
    ("Parking by Guesswork", "Maps and luck — no real-time availability, ever."),
    ("Locked-Out Supply", "Idle vehicles and idle parking have no easy way to get listed."),
    ("Manual Societies", "Registers, security guards, phone calls. No digital workflow.")
]
for (title, desc), (l, t) in zip(limits, coords2):
    add_card(s4, l, t, Inches(5.7), Inches(2.0), title, desc, idx="GAP ANALYSIS", border_color=C_DANGER)

# ---------------- SLIDE 5: Key Difficulties ----------------
s5 = prs.slides.add_slide(blank_layout)
set_bg(s5, C_DARK)
add_header(s5, "Key Difficulties", "Six friction points", ghost_num="05")

diffs = [
    ("Two apps, one trip", "Separate searches for vehicle and parking."),
    ("No live availability", "Parking status is always a guess."),
    ("No trust layer", "Listings lack verification."),
    ("Static pricing", "Completely blind to real demand."),
    ("Unclear society rules", "Owners afraid to rent slots out."),
    ("No coordination", "Miss the parking, the whole trip fails.")
]
coords_diff = [
    (Inches(0.8), Inches(2.2)), (Inches(6.8), Inches(2.2)),
    (Inches(0.8), Inches(3.8)), (Inches(6.8), Inches(3.8)),
    (Inches(0.8), Inches(5.4)), (Inches(6.8), Inches(5.4))
]
for (title, desc), (l, t) in zip(diffs, coords_diff):
    add_card(s5, l, t, Inches(5.7), Inches(1.35), f"✕  {title}", desc)

# ---------------- SLIDE 6: Why It Matters (Light) ----------------
s6 = prs.slides.add_slide(blank_layout)
set_bg(s6, C_YELLOW)
add_header(s6, "Why It Matters", "Idle to useful", is_light=True, ghost_num="06")

matters = [
    ("TIME SAVED", "Travelers get vehicle + parking in one request — less effort, fewer failures."),
    ("IDLE → INCOME", "Parked cars and empty slots start earning for their owners."),
    ("LESS CONGESTION", "Better use of existing private parking means fewer cars circling streets."),
    ("SOCIETIES, DIGITIZED", "A safe, digital path to monetize unused slots — no more paper registers.")
]
for (title, desc), (l, t) in zip(matters, coords2):
    add_card(s6, l, t, Inches(5.7), Inches(2.0), title, desc, is_light=True)

# ---------------- SLIDE 7: The AI Solution ----------------
s7 = prs.slides.add_slide(blank_layout)
set_bg(s7, C_DARK)
add_header(s7, "The AI Solution", "The Journey Agent", ghost_num="07")

# Request Box
req_box = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.2), Inches(5.2), Inches(4.5))
req_box.fill.solid()
req_box.fill.fore_color.rgb = C_DARK2
req_box.line.color.rgb = C_YELLOW
req_box.line.width = Pt(2)
tf = req_box.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.3)
tf.margin_top = Inches(0.3)
p0 = tf.paragraphs[0]
p0.text = "// ONE NATURAL LANGUAGE REQUEST"
p0.font.name = 'Consolas'
p0.font.size = Pt(10)
p0.font.color.rgb = C_YELLOW
p0.space_after = Pt(20)

p1 = tf.add_paragraph()
p1.text = '"I need a BIKE tomorrow,\n10 AM – 6 PM,\nnear AIIMS BHOPAL,\nwith PARKING."'
p1.font.name = 'Consolas'
p1.font.size = Pt(17)
p1.font.color.rgb = C_BONE

# Agents Grid
agents_list = [
    ("A1", "Vehicle Agent"), ("A2", "Parking Agent"),
    ("A3", "Verification Agent"), ("A4", "Matching Agent"),
    ("A5", "Pricing Agent"), ("A6", "Risk Agent")
]
for i, (code, aname) in enumerate(agents_list):
    col = i % 2
    row = i // 2
    al = Inches(6.5) + col * Inches(3.0)
    at = Inches(2.2) + row * Inches(1.1)
    abox = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, al, at, Inches(2.8), Inches(0.9))
    abox.fill.solid()
    abox.fill.fore_color.rgb = C_DARK2
    abox.line.color.rgb = C_LINE
    tf_a = abox.text_frame
    p = tf_a.paragraphs[0]
    p.text = f"{code}  {aname}"
    p.font.name = 'Impact'
    p.font.size = Pt(15)
    p.font.color.rgb = C_YELLOW if col == 0 else C_BONE

out_box = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.5), Inches(5.7), Inches(5.8), Inches(1.0))
out_box.fill.solid()
out_box.fill.fore_color.rgb = C_YELLOW
out_box.line.fill.background()
tf_out = out_box.text_frame
p = tf_out.paragraphs[0]
p.text = "→ ONE COMBINED PRICE · ONE BOOKING · DIGITAL GATE PASS"
p.font.name = 'Impact'
p.font.size = Pt(14)
p.font.color.rgb = C_DARK
p.alignment = PP_ALIGN.CENTER

# ---------------- SLIDE 8: Who Will Use It (Light) ----------------
s8 = prs.slides.add_slide(blank_layout)
set_bg(s8, C_YELLOW)
add_header(s8, "Who Will Use It", "One platform, four roles", is_light=True, ghost_num="08")

roles = [
    ("01", "Renters & Travelers", "Book a full journey — vehicle plus parking — in one go."),
    ("02", "Vehicle Owners", "List idle cars and bikes; earn while they're parked."),
    ("03", "Parking Hosts", "List driveways, garages, and slots with live availability."),
    ("04", "Societies (RWAs)", "Bulk-list unused parking with a digital approval workflow.")
]
for i, (num, title, desc) in enumerate(roles):
    l = Inches(0.8) + i * Inches(2.95)
    add_card(s8, l, Inches(2.2), Inches(2.8), Inches(4.5), title, desc, idx=f"ROLE / {num}", is_light=True)

# ---------------- SLIDE 9: Core Features ----------------
s9 = prs.slides.add_slide(blank_layout)
set_bg(s9, C_DARK)
add_header(s9, "Core Features", "What ships in the box", ghost_num="09")

feats = [
    ("VEHICLES", "• Listing, search & booking\n• Owner verification & real-time dashboard"),
    ("PARKING", "• Listing with real-time availability\n• Host dashboard & slot management"),
    ("JOURNEY BOOKING", "• Vehicle + parking bundled in one price\n• Digital gate pass included automatically"),
    ("FOR SOCIETIES", "• Bulk slot listing & visitor passes\n• Digital approval & security workflow")
]
for (title, desc), (l, t) in zip(feats, coords2):
    add_card(s9, l, t, Inches(5.7), Inches(2.0), title, desc)

# ---------------- SLIDE 10: Security & Trust ----------------
s10 = prs.slides.add_slide(blank_layout)
set_bg(s10, C_DARK)
add_header(s10, "Security & Trust", "Trust is the product", ghost_num="10")

locks = [
    ("KYC + Docs", "Identity checks; vehicle & parking ownership verified."),
    ("Fraud Detection", "Photo & location verification; anomaly monitoring."),
    ("Escrow Payments", "Money held securely until the journey completes."),
    ("Gate Passes", "QR / OTP entry; geofenced check-in & check-out."),
    ("Access Control", "Role-based permissions and full audit logs."),
    ("Encryption", "All data encrypted end to end.")
]
coords_lock = [
    (Inches(0.8), Inches(2.2)), (Inches(4.8), Inches(2.2)), (Inches(8.8), Inches(2.2)),
    (Inches(0.8), Inches(4.4)), (Inches(4.8), Inches(4.4)), (Inches(8.8), Inches(4.4))
]
for (title, desc), (l, t) in zip(locks, coords_lock):
    add_card(s10, l, t, Inches(3.7), Inches(2.0), title, desc, idx="SECURITY PROTOCOL")

# ---------------- SLIDE 11: AI Capabilities ----------------
s11 = prs.slides.add_slide(blank_layout)
set_bg(s11, C_DARK)
add_header(s11, "AI Capabilities", "The intelligence layer", ghost_num="11")

ais = [
    ("01", "Natural-language understanding", "Plain requests like the example — parsed into a full trip."),
    ("02", "Smart matching", "Best vehicle + parking combination, chosen together."),
    ("03", "Dynamic pricing", "Prices flex with real-time demand."),
    ("04", "Computer-vision verification", "Photos checked automatically for accuracy."),
    ("05", "Fraud & risk scoring", "Every booking risk-assessed before confirmation."),
    ("06", "Geofenced check-in/out", "Arrival and departure detected on location."),
    ("07", "Overstay detection", "Time-limit breaches flagged automatically."),
    ("08", "AI support agent", "Handles common issues without a human queue.")
]
for i, (num, title, desc) in enumerate(ais):
    col = i // 4
    row = i % 4
    l = Inches(0.8) + col * Inches(6.0)
    t = Inches(2.2) + row * Inches(1.2)
    add_card(s11, l, t, Inches(5.7), Inches(1.05), f"{num}  {title}", desc)

# ---------------- SLIDE 12: Build Plan ----------------
s12 = prs.slides.add_slide(blank_layout)
set_bg(s12, C_DARK)
add_header(s12, "Build Plan", "Four phases, one road", ghost_num="12")

phases = [
    ("MVP 1", "MARKETPLACE", "Basic vehicle & parking marketplace with simple pricing."),
    ("MVP 2", "JOURNEY AGENT", "Introduce the agentic coordinator — one request, full journey."),
    ("ADVANCED", "SOCIETY LAYER", "RWA compliance, gate passes, geofencing, overstay handling."),
    ("FINAL", "HARDENING", "Agent permissions, safety guardrails, human-review escalation, observability dashboards.")
]
for i, (phase_tag, title, desc) in enumerate(phases):
    l = Inches(0.8) + i * Inches(2.95)
    is_final = (i == 3)
    add_card(s12, l, Inches(2.2), Inches(2.8), Inches(4.5), title, desc, idx=f"MILESTONE / {phase_tag}", border_color=(C_YELLOW if is_final else C_LINE))

# ---------------- SLIDE 13: Closer ----------------
s13 = prs.slides.add_slide(blank_layout)
set_bg(s13, C_DARK)
add_header(s13, "ShareDrive", "", ghost_num="13")

tb_c = s13.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.5), Inches(4.5))
tf_c = tb_c.text_frame
tf_c.word_wrap = True

p = tf_c.paragraphs[0]
p.text = "ONE REQUEST."
p.font.name = 'Impact'
p.font.size = Pt(64)
p.font.color.rgb = C_BONE

p2 = tf_c.add_paragraph()
p2.text = "ONE JOURNEY."
p2.font.name = 'Impact'
p2.font.size = Pt(64)
p2.font.color.rgb = C_YELLOW
p2.space_after = Pt(20)

p3 = tf_c.add_paragraph()
p3.text = "Vehicle + parking, matched by AI, booked as one, opened with a pass."
p3.font.name = 'Calibri'
p3.font.size = Pt(22)
p3.font.color.rgb = C_MUTED

# Save to Desktop
desktop_dir = r"C:\Users\JHSS\OneDrive\Desktop"
if not os.path.exists(desktop_dir):
    desktop_dir = os.path.join(os.path.expanduser("~"), "Desktop")
os.makedirs(desktop_dir, exist_ok=True)
desktop_path = os.path.join(desktop_dir, "ShareDrive_Presentation.pptx")
prs.save(desktop_path)
print(f"SUCCESS: Saved to {desktop_path}")

