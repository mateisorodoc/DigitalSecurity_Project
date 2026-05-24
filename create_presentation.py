"""
Generate a PowerPoint presentation for the WiZ Smart Bulb Security Assessment project.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Create presentation with widescreen layout
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color scheme
DARK_BG = RGBColor(0x1A, 0x1A, 0x2E)
ACCENT_RED = RGBColor(0xE7, 0x4C, 0x3C)
ACCENT_BLUE = RGBColor(0x3498, 0xDB, 0xFF)[:3] if False else RGBColor(0x34, 0x98, 0xDB)
ACCENT_GREEN = RGBColor(0x2E, 0xCC, 0x71)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xBD, 0xC3, 0xC7)
DARK_GRAY = RGBColor(0x2C, 0x3E, 0x50)
ORANGE = RGBColor(0xF3, 0x9C, 0x12)
YELLOW = RGBColor(0xF1, 0xC4, 0x0F)


def set_slide_bg(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text_box(slide, left, top, width, height, text, font_size=18,
                 bold=False, color=WHITE, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_bullet_slide(slide, bullets, left, top, width, height,
                     font_size=20, color=WHITE, bullet_color=None):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Handle indented bullets
        if bullet.startswith("  "):
            p.level = 1
            p.text = bullet.strip()
            p.font.size = Pt(font_size - 2)
        else:
            p.text = bullet
            p.font.size = Pt(font_size)

        p.font.color.rgb = color
        p.font.name = "Calibri"
        p.space_after = Pt(8)

    return txBox


def make_title_bar(slide, title_text):
    """Add a consistent title bar to content slides."""
    # Title background bar
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(1.2)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_GRAY
    shape.line.fill.background()

    add_text_box(slide, Inches(0.6), Inches(0.2), Inches(12), Inches(0.9),
                 title_text, font_size=32, bold=True, color=WHITE)


# ============================================================
# SLIDE 1: Title
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
set_slide_bg(slide, DARK_BG)

add_text_box(slide, Inches(1), Inches(1.5), Inches(11), Inches(1.5),
             "Security Assessment of WiZ Smart Bulbs",
             font_size=44, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(1), Inches(3.2), Inches(11), Inches(1),
             "Exploiting IoT Protocol Vulnerabilities in Consumer Smart Lighting",
             font_size=24, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Separator line
shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(4), Inches(4.4), Inches(5.333), Inches(0.03)
)
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_RED
shape.line.fill.background()

add_text_box(slide, Inches(1), Inches(5.0), Inches(11), Inches(0.6),
             "Sorodoc Matei", font_size=22, color=WHITE, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(1), Inches(5.6), Inches(11), Inches(0.6),
             "Digital Security Project  |  2026",
             font_size=18, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 2: Motivation & Context
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Motivation & Context")

bullets = [
    "IoT devices are proliferating in homes and offices",
    "  Over 15 billion IoT devices deployed globally (2024)",
    "Smart lighting is one of the most popular IoT categories",
    "  WiZ (Signify/Philips) — budget-friendly, widely available",
    "Consumer IoT often prioritizes convenience over security",
    "  No authentication? No encryption? Let's find out.",
    "Research question: How vulnerable is a popular smart bulb",
    "  to attacks from any device on the same Wi-Fi network?"
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=22, color=WHITE)


# ============================================================
# SLIDE 3: Target Device & Protocol
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Target: WiZ Smart Bulb")

# Left column - Device info
bullets_left = [
    "Device: WiZ Connected LED Bulb",
    "Protocol: UDP port 38899 (plaintext JSON)",
    "Control: Local network, no cloud required",
    "Discovery: Broadcast on 255.255.255.255",
    "Commands: JSON-RPC style messages",
    "Authentication: NONE",
    "Encryption: NONE",
]
add_bullet_slide(slide, bullets_left, Inches(0.8), Inches(1.6), Inches(5.5), Inches(5),
                 font_size=20, color=WHITE)

# Right column - Protocol example
add_text_box(slide, Inches(7), Inches(1.8), Inches(5.5), Inches(0.5),
             "Example Command (turn on, red):", font_size=16, bold=True, color=ACCENT_BLUE)

code_text = '{\n  "method": "setPilot",\n  "params": {\n    "state": true,\n    "r": 255, "g": 0, "b": 0,\n    "dimming": 100\n  }\n}'
txBox = slide.shapes.add_textbox(Inches(7), Inches(2.4), Inches(5.5), Inches(3))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = code_text
p.font.size = Pt(15)
p.font.color.rgb = ACCENT_GREEN
p.font.name = "Courier New"

add_text_box(slide, Inches(7), Inches(5.6), Inches(5.5), Inches(0.8),
             "→ Anyone on the Wi-Fi can send this.\n→ No tokens, keys, or handshakes.",
             font_size=16, color=ORANGE)


# ============================================================
# SLIDE 4: Attack Surface & Methodology
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Attack Surface & Methodology")

bullets = [
    "Tools developed:",
    "  Python GUI attack tool (wiz_demo_ui.py)",
    "  Wireshark packet captures for protocol analysis",
    "",
    "Attack categories tested:",
    "  1. Reconnaissance — broadcast discovery, info disclosure",
    "  2. Unauthorized Control — full device takeover",
    "  3. Replay Attacks — no freshness mechanisms",
    "  4. Denial of Service — lockout, strobe, flood",
    "  5. Amplification — UDP reflection potential",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=21, color=WHITE)


# ============================================================
# SLIDE 5: Vulnerability 1 — No Authentication
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Vuln #1: Zero Authentication")

# Severity badge
shape = slide.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.5), Inches(0.2), Inches(2.5), Inches(0.7)
)
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_RED
shape.line.fill.background()
tf = shape.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.text = "CRITICAL"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

bullets = [
    "No authentication required to control the bulb",
    "Any device on the same Wi-Fi network can:",
    "  • Turn the bulb ON/OFF",
    "  • Change color, brightness, temperature",
    "  • Read device configuration and firmware info",
    "  • Read MAC address, home ID, network info",
    "",
    "Impact: Complete unauthorized device control",
    "  An attacker with Wi-Fi access has FULL control",
    "  equivalent to the legitimate owner.",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=21, color=WHITE)


# ============================================================
# SLIDE 6: Vulnerability 2 — Replay & No Encryption
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Vuln #2: No Encryption & Replay Attacks")

# Severity badge
shape = slide.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.5), Inches(0.2), Inches(2.5), Inches(0.7)
)
shape.fill.solid()
shape.fill.fore_color.rgb = ORANGE
shape.line.fill.background()
tf = shape.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.text = "HIGH"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

bullets = [
    "All traffic is plaintext UDP — easily sniffable",
    "No timestamps, nonces, or sequence numbers",
    "Captured commands can be replayed indefinitely",
    "",
    "Attack demonstrated:",
    "  1. Sniff legitimate command with Wireshark",
    "  2. Save raw UDP payload (50-100 bytes)",
    "  3. Replay it any time → bulb executes it",
    "",
    "All replayed commands accepted without any verification",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=21, color=WHITE)


# ============================================================
# SLIDE 7: Vulnerability 3 — Denial of Service
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Vuln #3: Denial of Service Attacks")

# Severity badge
shape = slide.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.5), Inches(0.2), Inches(2.5), Inches(0.7)
)
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_RED
shape.line.fill.background()
tf = shape.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.text = "CRITICAL"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

bullets = [
    "Persistent Lockout:",
    "  Flood 'state: false' commands → user cannot turn ON",
    "  Only ~3 KB/s bandwidth needed, runs indefinitely",
    "",
    "Seizure-Frequency Strobe:",
    "  Rapid ON/OFF cycling at 3–30 Hz (epilepsy danger zone)",
    "  Physical health hazard from a software attack",
    "",
    "Toggle Flood & Forced Pulse:",
    "  Continuous flickering/pulsing overrides the WiZ app",
    "  User's only recourse: physically unplug the bulb",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=20, color=WHITE)


# ============================================================
# SLIDE 8: Vulnerability 4 — UDP Amplification
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Vuln #4: UDP Amplification (DDoS Reflector)")

# Severity badge
shape = slide.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.5), Inches(0.2), Inches(2.5), Inches(0.7)
)
shape.fill.solid()
shape.fill.fore_color.rgb = ORANGE
shape.line.fill.background()
tf = shape.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.text = "HIGH"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

bullets = [
    "Bulb responds to ANY UDP packet — no validation",
    "Response is larger than request (amplification)",
    "",
    "Measured amplification ratios:",
    "  getPilot:         ~2-3x",
    "  getSystemConfig:  ~4-6x",
    "  getModelConfig:   ~5-8x",
    "",
    "Exploit scenario:",
    "  Spoof source IP → bulb sends response to victim",
    "  Thousands of bulbs = distributed amplification attack",
    "  Bulbs become unwitting participants in DDoS",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=20, color=WHITE)


# ============================================================
# SLIDE 9: Live Demo / Tool Overview
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Demo Tool: wiz_demo_ui.py")

bullets = [
    "Custom Python GUI for live attack demonstration",
    "",
    "Features:",
    "  • One-click connection to target bulb via UDP",
    "  • Reconnaissance: broadcast scan, info extraction",
    "  • Control: unauthorized color/state changes",
    "  • DoS: lockout, strobe, pulse, toggle flood",
    "  • Measurement: amplification ratios",
    "  • Safety: stop button & auto-restore",
    "",
    "No external dependencies beyond Python + tkinter",
    "Network captures (pcapng) confirm traffic patterns",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=21, color=WHITE)


# ============================================================
# SLIDE 10: Recommendations
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Recommendations & Mitigations")

bullets = [
    "For the Manufacturer (Signify/WiZ):",
    "  • Implement mutual authentication (e.g., pre-shared key)",
    "  • Encrypt commands (TLS-PSK or DTLS for UDP)",
    "  • Add nonces/timestamps to prevent replay",
    "  • Rate-limit incoming commands per source",
    "  • Validate source before responding (anti-amplification)",
    "",
    "For Users/Network Admins:",
    "  • Isolate IoT devices on a separate VLAN/subnet",
    "  • Use firewall rules to restrict UDP 38899 access",
    "  • Monitor for unusual broadcast traffic",
    "  • Prefer IoT devices with cloud-only control (authenticated)",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=20, color=WHITE)


# ============================================================
# SLIDE 11: Conclusions
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)
make_title_bar(slide, "Conclusions")

bullets = [
    "WiZ smart bulbs have ZERO security on local protocol",
    "",
    "Any Wi-Fi device can fully control, disrupt, or weaponize them",
    "",
    "Key findings:",
    "  • No authentication → complete device takeover",
    "  • No encryption → traffic sniffing & replay",
    "  • No rate limiting → denial of service attacks",
    "  • Amplification → potential DDoS reflector",
    "  • Physical safety risk → seizure-frequency strobe",
    "",
    "IoT security remains a critical unsolved challenge",
    "in consumer-grade devices.",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5),
                 font_size=21, color=WHITE)


# ============================================================
# SLIDE 12: Q&A
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)

add_text_box(slide, Inches(1), Inches(2.5), Inches(11.333), Inches(1.5),
             "Questions?",
             font_size=52, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)

# Separator
shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(4.2), Inches(4.333), Inches(0.03)
)
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_BLUE
shape.line.fill.background()

add_text_box(slide, Inches(1), Inches(4.8), Inches(11.333), Inches(1),
             "Sorodoc Matei  —  Digital Security Project 2026",
             font_size=18, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

add_text_box(slide, Inches(1), Inches(5.5), Inches(11.333), Inches(1),
             "Tool: wiz_demo_ui.py  |  Captures: wiz_capture.pcapng, wizBulb_v1.pcapng",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)


# ============================================================
# SAVE
# ============================================================
output_path = "/Users/mateisorodoc/Facultate/Anul4/Sem2/DigitalSecurity_Project/WiZ_Security_Assessment_Presentation.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Slides: {len(prs.slides)}")
