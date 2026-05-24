"""
Generate the Digital Security Project documentation as a Word (.docx) file.
Topic: Security Assessment of the Philips WiZ Smart Light Bulb
Author: Sorodoc Matei
Specialization: Automatica - Informatica aplicata
Year: 2026
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
import os

doc = Document()

# ============================================================
# STYLES SETUP
# ============================================================
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

for i in range(1, 4):
    heading_style = doc.styles[f'Heading {i}']
    heading_style.font.name = 'Times New Roman'
    heading_style.font.color.rgb = RGBColor(0, 0, 0)

# ============================================================
# HELPER FUNCTIONS
# ============================================================
def add_page_break():
    doc.add_page_break()

def add_centered_paragraph(text, bold=False, size=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    return p

def add_paragraph(text, bold=False, italic=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    return p

def add_code_block(code_text, max_lines=40):
    lines = code_text.strip().split('\n')
    if len(lines) > max_lines:
        display = '\n'.join(lines[:max_lines]) + f'\n\n... ({len(lines) - max_lines} more lines)'
    else:
        display = code_text.strip()
    p = doc.add_paragraph()
    run = p.add_run(display)
    run.font.name = 'Consolas'
    run.font.size = Pt(8)
    p.paragraph_format.left_indent = Cm(0.5)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    return p

def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True

    for row_data in rows:
        row_cells = table.add_row().cells
        for i, cell_text in enumerate(row_data):
            row_cells[i].text = str(cell_text)

    return table

def read_script(filename):
    filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

# ============================================================
# TITLE PAGE
# ============================================================
doc.add_paragraph()
doc.add_paragraph()
add_centered_paragraph("TECHNICAL UNIVERSITY OF CLUJ-NAPOCA", bold=True, size=14)
add_centered_paragraph("FACULTY OF AUTOMATION AND COMPUTER SCIENCE", bold=True, size=13)
doc.add_paragraph()
doc.add_paragraph()
add_centered_paragraph("Security Assessment of the Philips WiZ Smart Light Bulb", bold=True, size=16)
doc.add_paragraph()
add_centered_paragraph("DIGITAL SECURITY PROJECT", bold=True, size=14)
doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.add_run("Author: ").bold = True
p.add_run("Sorodoc Matei")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.add_run("Specialization: ").bold = True
p.add_run("Automatica - Informatica aplicata")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.add_run("Year: ").bold = True
p.add_run("2026")

add_page_break()

# ============================================================
# TABLE OF CONTENTS
# ============================================================
doc.add_heading('Table of Contents', level=1)
toc_items = [
    ("1. Introduction", "3"),
    ("2. Theoretical Background", "4"),
    ("   2.1. The WiZ Protocol", "4"),
    ("   2.2. Types of Network Attacks", "5"),
    ("   2.3. Threat Model", "6"),
    ("3. Testing Setup and Methodology", "7"),
    ("4. Attacks and Results", "8"),
    ("   4.1. Reconnaissance and Information Disclosure", "8"),
    ("   4.2. Unauthorized Device Control", "9"),
    ("   4.3. Denial-of-Service: Device Lockout", "10"),
    ("   4.4. Denial-of-Service: Seizure-Frequency Strobe", "11"),
    ("   4.5. UDP Amplification Attack", "12"),
    ("   4.6. Replay Attack", "13"),
    ("5. Comparison of Attacks", "14"),
    ("6. Risk Assessment and Mitigation", "15"),
    ("7. Conclusions", "16"),
    ("Bibliography", "17"),
]
for item, page in toc_items:
    p = doc.add_paragraph()
    p.add_run(f"{item} {'.' * (55 - len(item))} {page}")
    p.paragraph_format.space_after = Pt(2)

add_page_break()

# ============================================================
# CHAPTER 1: INTRODUCTION
# ============================================================
doc.add_heading('1. Introduction', level=1)

doc.add_paragraph(
    "Smart home devices are becoming common in everyday life. Light bulbs, thermostats, "
    "cameras, and speakers now connect to WiFi and can be controlled from a phone. However, "
    "many of these devices were designed with convenience as the priority, not security. "
    "This creates real risks for people who use them."
)

doc.add_paragraph(
    "The Philips WiZ smart light bulb is one such device. It connects directly to a home WiFi "
    "network and is controlled through a mobile app or voice assistants like Google Home. Unlike "
    "the Philips Hue system (which uses a dedicated Zigbee bridge as a gateway), WiZ bulbs "
    "communicate using a simple UDP-based protocol on port 38899. The messages are sent in "
    "plaintext JSON with no encryption and no authentication."
)

doc.add_paragraph(
    "The goal of this project is to perform a practical security assessment of the WiZ bulb "
    "(firmware 1.37.0, the latest version at the time of testing). Specifically, the project:"
)

doc.add_paragraph(
    "- Identifies what attacks are possible against the device\n"
    "- Implements working exploit scripts for each vulnerability\n"
    "- Measures the real-world impact of each attack\n"
    "- Compares the different attack types in terms of complexity, impact, and risk\n"
    "- Proposes practical solutions for each vulnerability"
)

doc.add_paragraph(
    "All testing was performed on the author's own device on a private network. "
    "The attacks assume the attacker is on the same WiFi network as the bulb, which is a "
    "realistic scenario in shared apartments, offices, hotels, or any network where multiple "
    "people are connected."
)

add_page_break()

# ============================================================
# CHAPTER 2: THEORETICAL BACKGROUND
# ============================================================
doc.add_heading('2. Theoretical Background', level=1)

doc.add_heading('2.1. The WiZ Protocol', level=2)

doc.add_paragraph(
    "The WiZ bulb uses a custom application-layer protocol over UDP (User Datagram Protocol) "
    "on port 38899. All messages are JSON objects sent as plaintext. There is no TLS, DTLS, "
    "or any form of encryption. The protocol is stateless: each command is independent, and "
    "there is no session or connection concept."
)

doc.add_paragraph(
    "A typical command looks like this:"
)

add_code_block('{"method": "setPilot", "params": {"state": true, "r": 255, "g": 0, "b": 0}}')

doc.add_paragraph(
    "The bulb responds with a JSON confirmation:"
)

add_code_block('{"method": "setPilot", "result": {"success": true}}')

doc.add_paragraph(
    "Key characteristics of the protocol:"
)

doc.add_paragraph(
    "- No authentication: any device that can send UDP packets can control the bulb\n"
    "- No encryption: all commands and responses are in plaintext\n"
    "- No rate limiting: the bulb accepts commands as fast as the network allows\n"
    "- No source validation: the bulb does not check who is sending the command\n"
    "- Broadcast support: a single message to 255.255.255.255 reaches all bulbs on the network"
)

doc.add_paragraph(
    "Through testing, the following methods were found accessible on firmware 1.37.0:"
)

add_table(
    ["Method", "Type", "Access", "What it does"],
    [
        ["getPilot", "Query", "Open", "Returns current state (on/off, color, brightness)"],
        ["getSystemConfig", "Query", "Open", "Returns MAC, firmware version, homeId, roomId"],
        ["getUserConfig", "Query", "Open", "Returns user preferences and settings"],
        ["getDevInfo", "Query", "Open", "Returns hardware module info"],
        ["getModelConfig", "Query", "Open", "Returns hardware capabilities and PWM ranges"],
        ["getPower", "Query", "Open", "Returns power consumption"],
        ["setPilot", "Control", "Open", "Full control: on/off, color, brightness, scene"],
        ["pulse", "Control", "Open", "Forces brightness oscillation for a set duration"],
        ["registration", "Config", "Partial", "Register as controller (homeId check only)"],
        ["reboot", "System", "Blocked", "Patched in firmware 1.37.0"],
        ["reset", "System", "Blocked", "Patched in firmware 1.37.0"],
        ["setWifiConfig", "Config", "Removed", "Completely removed from firmware"],
    ]
)

doc.add_paragraph(
    "The important takeaway: 7 out of 12 methods are completely open. The ones that were "
    "patched (reboot, reset, setWifiConfig) are system-level commands. But the everyday "
    "control commands (setPilot, pulse) remain wide open because the protocol simply has "
    "no concept of authentication."
)

doc.add_heading('2.2. Types of Network Attacks', level=2)

doc.add_paragraph(
    "Before describing the specific vulnerabilities found, it is useful to understand the "
    "general categories of attacks that apply to network protocols. The attacks in this "
    "project fall into four well-known categories:"
)

add_paragraph("1. Reconnaissance / Information Disclosure", bold=True)
doc.add_paragraph(
    "The attacker collects information about the target without modifying anything. "
    "In a network context, this means discovering what devices exist, what services they "
    "run, and what data they expose. This is usually the first step before any other attack. "
    "The WiZ bulb responds to unauthenticated queries with its full configuration, making "
    "reconnaissance trivial."
)

add_paragraph("2. Unauthorized Access / Spoofing", bold=True)
doc.add_paragraph(
    "The attacker sends commands that should require authorization but are accepted anyway. "
    "In the WiZ case, since there is no authentication at all, ANY device on the network "
    "can send control commands. This is not a sophisticated attack - it is simply sending "
    "a UDP packet. The lack of authentication makes spoofing unnecessary: the attacker does "
    "not even need to pretend to be a legitimate controller."
)

add_paragraph("3. Denial of Service (DoS)", bold=True)
doc.add_paragraph(
    "The attacker makes the device unavailable to its legitimate user. There are two variants "
    "found in this project:\n"
    "- Command flooding (lockout): sending OFF commands faster than the app sends ON commands, "
    "so the user's commands never take effect.\n"
    "- Forced effects (strobe/pulse): making the bulb behave dangerously (rapid flashing) so "
    "that even though the device is 'working', it is unusable or hazardous.\n\n"
    "The key difference from traditional network DoS: here the device still processes all "
    "packets normally. It is not crashed or overwhelmed - it simply obeys the attacker's "
    "commands preferentially because the attacker sends them faster."
)

add_paragraph("4. Amplification / Reflection", bold=True)
doc.add_paragraph(
    "The attacker exploits the bulb to attack a third party. Since UDP does not verify "
    "source addresses, the attacker sends requests to the bulb with a forged source IP "
    "(the victim's IP). The bulb sends its larger response to the victim. If the response "
    "is bigger than the request, the attacker achieves traffic amplification. This is the "
    "same principle behind major DDoS attacks using DNS or NTP servers, but here applied "
    "to IoT devices."
)

add_paragraph("5. Replay Attack", bold=True)
doc.add_paragraph(
    "The attacker captures a legitimate command and re-sends it later. Since WiZ messages "
    "contain no timestamp, sequence number, or nonce, previously captured commands are always "
    "accepted. The same 'turn off' command works indefinitely because the protocol has no "
    "concept of message freshness."
)

doc.add_heading('2.3. Threat Model', level=2)

doc.add_paragraph(
    "The threat model defines who the attacker is and what they can do:"
)

doc.add_paragraph(
    "- The attacker is on the same WiFi network as the WiZ bulb\n"
    "- They can send and receive UDP packets (any programming language, no special tools)\n"
    "- They know that WiZ uses port 38899 (this is publicly documented)\n"
    "- They have no physical access to the device\n"
    "- They do not have the WiFi password - they are already connected (e.g., guest network, "
    "shared apartment, compromised device on the network)"
)

doc.add_paragraph(
    "This is a realistic threat model. In many real-world situations, multiple users share "
    "the same WiFi: university dormitories, co-working spaces, Airbnb rentals, or even "
    "a household where one family member is curious. The attacker only needs a Python script "
    "and network access."
)

add_page_break()

# ============================================================
# CHAPTER 3: TESTING SETUP AND METHODOLOGY
# ============================================================
doc.add_heading('3. Testing Setup and Methodology', level=1)

doc.add_heading('3.1. Equipment', level=2)

add_table(
    ["Component", "Details"],
    [
        ["Target Device", "Philips WiZ Smart LED Bulb (WiFi, E27, RGBC)"],
        ["Module", "ESP24_SHRGBC_01 (ESP8266-based)"],
        ["Firmware", "1.37.0 (latest at time of testing)"],
        ["Target IP", "192.168.1.131 (MAC: 44:4F:8E:CC:33:42)"],
        ["Attacker", "Laptop, Python 3.10, IP: 192.168.1.143"],
        ["Legitimate User", "WiZ mobile app on phone, IP: 192.168.1.132"],
        ["Network", "WPA2 home WiFi, 2.4 GHz, single /24 subnet"],
        ["Tools", "8 custom Python scripts (standard library only)"],
    ]
)

doc.add_heading('3.2. Methodology', level=2)

doc.add_paragraph(
    "The assessment followed a structured approach in five phases:"
)

doc.add_paragraph(
    "Phase 1 - Discovery: Used UDP broadcast to find all WiZ devices on the network. "
    "Collected device information (IP, MAC, firmware, capabilities)."
)
doc.add_paragraph(
    "Phase 2 - Protocol Mapping: Probed all known and suspected protocol methods to "
    "identify which ones are accessible. Tested 113 method names through systematic fuzzing."
)
doc.add_paragraph(
    "Phase 3 - Exploitation: Developed attack scripts for each identified vulnerability. "
    "Each script demonstrates a specific attack type."
)
doc.add_paragraph(
    "Phase 4 - Measurement: Quantified the impact of each attack: command rates, "
    "strobe frequencies, amplification ratios, and whether the phone app can override "
    "the attack."
)
doc.add_paragraph(
    "Phase 5 - Firmware Analysis: Tested which attacks from previous research have been "
    "patched in firmware 1.37.0 and which remain exploitable."
)

doc.add_heading('3.3. Ethical Considerations', level=2)

doc.add_paragraph(
    "All testing was performed on the author's own device on a private home network. "
    "No third-party devices or networks were targeted. The amplification attack was "
    "only measured (no actual traffic was reflected to a victim). The scripts are for "
    "educational and research purposes only."
)

add_page_break()

# ============================================================
# CHAPTER 4: ATTACKS AND RESULTS
# ============================================================
doc.add_heading('4. Attacks and Results', level=1)

doc.add_paragraph(
    "This chapter documents each attack that was successfully performed against the WiZ bulb. "
    "For each attack, the description, method, measured results, and a code excerpt are provided."
)

# --- 4.1 Reconnaissance ---
doc.add_heading('4.1. Reconnaissance and Information Disclosure', level=2)

add_table(
    ["Property", "Value"],
    [
        ["Attack Type", "Passive / Active reconnaissance"],
        ["Severity", "Medium"],
        ["Script", "wiz_discover.py"],
        ["Difficulty", "Trivial - one UDP broadcast packet"],
    ]
)

doc.add_paragraph()
add_paragraph("What it does:", bold=True)
doc.add_paragraph(
    "Sends a single broadcast UDP packet to 255.255.255.255:38899. Every WiZ bulb on the "
    "network responds with its complete configuration: MAC address, firmware version, "
    "home/room identifiers, hardware module, and current state."
)

add_paragraph("Why it matters:", bold=True)
doc.add_paragraph(
    "An attacker can instantly discover all WiZ devices on a network without being detected. "
    "The information disclosed includes cloud identifiers (homeId, roomId) that could identify "
    "the household, and real-time state data that enables occupancy monitoring (is the light on? "
    "when does it turn off?). This is the first step for any further attack."
)

add_paragraph("Measured results:", bold=True)
doc.add_paragraph(
    "- Discovery time: < 2 seconds for all devices on the subnet\n"
    "- Data disclosed: MAC (444f8ecc3342), firmware (1.37.0), homeId (17149190), "
    "roomId (27833357), WiFi RSSI (-66 dBm), module type, all color/brightness settings\n"
    "- No detection: the query looks like normal WiZ app traffic"
)

add_code_block(read_script("wiz_discover.py"))

# --- 4.2 Unauthorized Control ---
doc.add_heading('4.2. Unauthorized Device Control', level=2)

add_table(
    ["Property", "Value"],
    [
        ["Attack Type", "Unauthorized access"],
        ["Severity", "Critical"],
        ["Script", "wiz_hijack.py"],
        ["Difficulty", "Trivial - send a setPilot command"],
    ]
)

doc.add_paragraph()
add_paragraph("What it does:", bold=True)
doc.add_paragraph(
    "Sends control commands (setPilot) to the bulb to change its color, brightness, on/off "
    "state, or scene. The attacker can also register themselves as a controller and extract "
    "all device configuration."
)

add_paragraph("Why it matters:", bold=True)
doc.add_paragraph(
    "Any device on the network has full control over the bulb - the same level of control as "
    "the legitimate owner. There is no way to distinguish between a command from the real "
    "WiZ app and a command from an attacker's script. The bulb simply obeys whoever talks to it."
)

add_paragraph("Measured results:", bold=True)
doc.add_paragraph(
    "- Full color/brightness control confirmed\n"
    "- On/off control confirmed\n"
    "- Controller registration accepted (with homeId)\n"
    "- All query methods respond without any credentials\n"
    "- Response time: < 50 ms per command"
)

add_code_block(read_script("wiz_hijack.py"))

add_page_break()

# --- 4.3 Device Lockout ---
doc.add_heading('4.3. Denial-of-Service: Device Lockout', level=2)

add_table(
    ["Property", "Value"],
    [
        ["Attack Type", "Denial of Service (command flooding)"],
        ["Severity", "Critical"],
        ["Script", "wiz_lockout.py"],
        ["Difficulty", "Easy - simple loop sending OFF commands"],
    ]
)

doc.add_paragraph()
add_paragraph("What it does:", bold=True)
doc.add_paragraph(
    "The attacker sends 'state: false' (turn OFF) commands as fast as possible in a loop. "
    "The WiZ app typically sends 1-2 commands per second when the user presses a button. "
    "The attacker sends 100-200+ commands per second. Since the bulb processes commands in "
    "order of arrival and there is no priority system, the attacker's OFF commands constantly "
    "override the user's ON commands. The result: the user taps 'ON' in the app, the light "
    "briefly flickers, then immediately goes back off."
)

add_paragraph("Important clarification:", bold=True)
doc.add_paragraph(
    "The lockout is active ONLY while the attack script is running. Once the attacker stops "
    "the script, normal control from the phone app is immediately restored. The vulnerability "
    "is not that the lockout is permanent - it is that the attacker can sustain it indefinitely "
    "with negligible resources (about 3 KB/s of bandwidth). The user has no way to regain "
    "control through the app while the attack is active; their options are to disconnect the "
    "bulb physically or to remove the attacker from the network."
)

add_paragraph("Why it matters:", bold=True)
doc.add_paragraph(
    "This is a denial-of-service attack that requires almost no bandwidth and cannot be "
    "stopped by the user through normal means (the app). An attacker on a shared WiFi "
    "could keep someone's lights off (or on, or flickering) as long as they want. The "
    "attack script can run on any device - even a cheap microcontroller like an ESP8266 "
    "(the same chip inside the bulb itself)."
)

add_paragraph("Measured results:", bold=True)
doc.add_paragraph(
    "- Command rate: 214 commands/second sustained\n"
    "- Bandwidth used: ~3 KB/s (negligible)\n"
    "- Phone app: completely unable to turn light ON during attack\n"
    "- Recovery: immediate once script stops - normal app control works again\n"
    "- Can run indefinitely with no degradation"
)

add_code_block(read_script("wiz_lockout.py"))

add_page_break()

# --- 4.4 Strobe ---
doc.add_heading('4.4. Denial-of-Service: Seizure-Frequency Strobe', level=2)

add_table(
    ["Property", "Value"],
    [
        ["Attack Type", "Denial of Service (forced hazardous behavior)"],
        ["Severity", "High"],
        ["Script", "wiz_lockout.py (phase 2), wiz_dos.py"],
        ["Difficulty", "Easy"],
    ]
)

doc.add_paragraph()
add_paragraph("What it does:", bold=True)
doc.add_paragraph(
    "The attacker rapidly alternates the bulb between states (e.g., red ON -> OFF -> blue ON -> OFF) "
    "at high frequency. Since the bulb accepts commands at 100+ per second and has no rate limiting, "
    "the effective flicker frequency reaches the 3-30 Hz range that is dangerous for people with "
    "photosensitive epilepsy."
)

add_paragraph("How it differs from the lockout:", bold=True)
doc.add_paragraph(
    "The lockout attack keeps the bulb in one state (OFF). The strobe attack rapidly cycles "
    "between multiple states. Both exploit the same root cause (no authentication + no rate "
    "limiting), but the strobe has an additional physical safety dimension: it can cause "
    "seizures in susceptible individuals."
)

doc.add_paragraph(
    "Additionally, the 'pulse' command provides another vector. A single pulse command forces "
    "the bulb to oscillate brightness for a configurable duration (tested up to 100 seconds). "
    "The attacker can re-send the pulse command every few seconds to maintain a continuous "
    "oscillation effect that overrides whatever the user tries to set."
)

add_paragraph("Measured results:", bold=True)
doc.add_paragraph(
    "- Strobe frequency achieved: 85 Hz (with ON/OFF cycling)\n"
    "- Effective visible flicker: ~21 Hz (within epilepsy danger range of 3-30 Hz)\n"
    "- Pulse command: accepted with delta up to 100, duration up to 100000 ms\n"
    "- Phone app: cannot stop the strobe while attack runs\n"
    "- Recovery: normal app control resumes when attack stops"
)

add_paragraph("Why it matters:", bold=True)
doc.add_paragraph(
    "This goes beyond a simple inconvenience. A flashing light at the wrong frequency can "
    "trigger epileptic seizures (affects approximately 1 in 4,000 people). In a hospital, "
    "school, or care facility, this could be a genuine physical safety hazard. The attacker "
    "only needs WiFi access and a few lines of Python code."
)

# --- 4.5 Amplification ---
doc.add_heading('4.5. UDP Amplification Attack', level=2)

add_table(
    ["Property", "Value"],
    [
        ["Attack Type", "Amplification / Reflection (DDoS enabler)"],
        ["Severity", "High"],
        ["Script", "wiz_amplification.py"],
        ["Difficulty", "Medium - requires IP spoofing capability"],
    ]
)

doc.add_paragraph()
add_paragraph("What it does:", bold=True)
doc.add_paragraph(
    "The attacker sends a small request to the WiZ bulb with a forged source IP address "
    "(the victim's IP). The bulb replies with a much larger response - but sends it to the "
    "victim, not back to the attacker. If the response is 10x larger than the request, the "
    "attacker effectively multiplies their bandwidth by 10x."
)

add_paragraph("How it differs from other attacks:", bold=True)
doc.add_paragraph(
    "This is the only attack in this project that targets a THIRD PARTY, not the bulb owner. "
    "The WiZ bulbs become unwitting participants in a DDoS (Distributed Denial-of-Service) "
    "attack against someone else on the internet. The bulb itself works normally - it just "
    "happens to also be flooding someone else with traffic."
)

add_paragraph("Measured results:", bold=True)

add_table(
    ["Method", "Request Size", "Response Size", "Amplification"],
    [
        ["getModelConfig", "42 bytes", "455 bytes", "10.8x"],
        ["getUserConfig", "41 bytes", "368 bytes", "9.0x"],
        ["getSystemConfig", "45 bytes", "290 bytes", "6.4x"],
        ["getDevInfo", "40 bytes", "195 bytes", "4.9x"],
        ["getPilot", "38 bytes", "156 bytes", "4.1x"],
        ["getPower", "39 bytes", "85 bytes", "2.2x"],
    ]
)

doc.add_paragraph()
doc.add_paragraph(
    "For context: DNS amplification (used in real DDoS attacks) achieves 28-54x. NTP monlist "
    "achieves 556x. The WiZ amplification of 10.8x is lower, but considering there are millions "
    "of WiZ bulbs deployed worldwide and they require zero authentication, the aggregate potential "
    "is significant."
)

add_code_block(read_script("wiz_amplification.py"))

add_page_break()

# --- 4.6 Replay ---
doc.add_heading('4.6. Replay Attack', level=2)

add_table(
    ["Property", "Value"],
    [
        ["Attack Type", "Replay"],
        ["Severity", "Medium"],
        ["Script", "wiz_replay.py"],
        ["Difficulty", "Easy - capture and re-send"],
    ]
)

doc.add_paragraph()
add_paragraph("What it does:", bold=True)
doc.add_paragraph(
    "The attacker captures a command sent to the bulb (e.g., by sniffing WiFi traffic) and "
    "re-sends the exact same bytes later. Since WiZ messages contain no timestamp, sequence "
    "number, or nonce, the replayed command is accepted and executed as if it were new."
)

add_paragraph("How it differs from unauthorized control:", bold=True)
doc.add_paragraph(
    "In the unauthorized control attack (4.2), the attacker crafts their own commands. "
    "In the replay attack, the attacker re-uses a command they observed. In practice, the "
    "difference is minimal for WiZ because the protocol has no authentication anyway - you "
    "can just write your own commands. However, replay attacks demonstrate an additional "
    "missing security layer (message freshness) that would matter if authentication were "
    "ever added."
)

add_paragraph("Measured results:", bold=True)
doc.add_paragraph(
    "- All captured commands replay successfully, regardless of age\n"
    "- No expiration: a command captured today works next week\n"
    "- Multiple replays of the same command all succeed\n"
    "- The protocol is fully deterministic: same action = same bytes every time"
)

add_code_block(read_script("wiz_replay.py"))

add_page_break()

# ============================================================
# CHAPTER 5: COMPARISON OF ATTACKS
# ============================================================
doc.add_heading('5. Comparison of Attacks', level=1)

doc.add_paragraph(
    "The following table summarizes and compares all the attacks documented in this project. "
    "Understanding the differences helps evaluate which vulnerabilities are most critical "
    "and which defenses would address the most issues."
)

add_table(
    ["Attack", "Type", "Target", "Severity", "Skill Needed", "Effect Duration"],
    [
        ["Recon (4.1)", "Information Gathering", "Bulb info", "Medium",
         "Minimal", "One-time scan"],
        ["Unauthorized Control (4.2)", "Spoofing / Access", "Bulb state", "Critical",
         "Minimal", "Instant, per-command"],
        ["Lockout (4.3)", "DoS - Flooding", "Legitimate user", "Critical",
         "Low", "While script runs"],
        ["Strobe (4.4)", "DoS - Hazardous", "Physical safety", "High",
         "Low", "While script runs"],
        ["Amplification (4.5)", "DDoS Reflection", "Third party", "High",
         "Medium", "While script runs"],
        ["Replay (4.6)", "Replay", "Bulb state", "Medium",
         "Low", "Per replayed command"],
    ]
)

doc.add_paragraph()
doc.add_heading('5.1. Key Differences Between Attacks', level=2)

add_paragraph("Who is the victim?", bold=True)
doc.add_paragraph(
    "Most attacks target the bulb owner (denying them control or violating their privacy). "
    "The amplification attack (4.5) is unique: it targets an arbitrary third party on the "
    "internet, using the bulbs as weapons. The bulb owner may not even notice their device "
    "is being used in a DDoS attack."
)

add_paragraph("Does the effect persist after the attack stops?", bold=True)
doc.add_paragraph(
    "No. All attacks in this assessment require the attacker to keep sending packets to "
    "maintain their effect. Once the attack script stops, normal phone app control is "
    "immediately restored. There is no permanent damage to the device. This is important: "
    "the vulnerability is that an attacker can sustain disruption indefinitely at very low "
    "cost, not that they cause permanent damage."
)

add_paragraph("What is the root cause?", bold=True)
doc.add_paragraph(
    "All six vulnerabilities share the same root cause: the WiZ protocol has NO "
    "authentication. If a proper authentication system were implemented, attacks 4.1 through "
    "4.6 would all be prevented. The lockout and strobe additionally exploit the lack of "
    "rate limiting - even with authentication, the bulb should not accept 200 commands per "
    "second from any single source."
)

add_paragraph("Complexity comparison:", bold=True)
doc.add_paragraph(
    "All attacks except amplification require only basic Python socket programming "
    "(5-20 lines of core code). The amplification attack additionally requires IP spoofing "
    "capability, which is typically only possible from certain network positions (raw sockets "
    "or compromised routers). This makes it slightly harder to execute in practice."
)

add_page_break()

# ============================================================
# CHAPTER 6: RISK ASSESSMENT AND MITIGATION
# ============================================================
doc.add_heading('6. Risk Assessment and Mitigation', level=1)

doc.add_heading('6.1. Risk Matrix', level=2)

doc.add_paragraph(
    "Risk is evaluated as the combination of likelihood (how easy is the attack to perform?) "
    "and impact (what happens if it succeeds?)."
)

add_table(
    ["Vulnerability", "Likelihood", "Impact", "Overall Risk"],
    [
        ["No Authentication (root cause)", "Very High", "Critical", "CRITICAL"],
        ["Device Lockout", "Very High", "High (user loses control)", "CRITICAL"],
        ["Seizure Strobe", "High", "High (physical safety)", "HIGH"],
        ["UDP Amplification", "Medium", "High (DDoS against 3rd party)", "HIGH"],
        ["Information Disclosure", "Very High", "Medium (privacy)", "MEDIUM"],
        ["Replay Attacks", "High", "Low (redundant with no-auth)", "MEDIUM"],
    ]
)

doc.add_heading('6.2. What the Manufacturer Already Fixed', level=2)

doc.add_paragraph(
    "Firmware 1.37.0 shows that the manufacturer (Signify/WiZ) is aware of security issues "
    "and has taken some steps:"
)

add_table(
    ["Attack", "Before 1.37.0", "After 1.37.0", "Status"],
    [
        ["Remote reboot", "Working", "Blocked", "Fixed"],
        ["Factory reset", "Working", "Blocked", "Fixed"],
        ["WiFi credential theft", "Working", "Method removed", "Fixed"],
        ["System config write", "Working", "Blocked", "Fixed"],
        ["Light control (setPilot)", "Working", "Working", "NOT fixed"],
        ["Forced pulse", "Working", "Working", "NOT fixed"],
        ["Device queries", "Working", "Working", "NOT fixed"],
    ]
)

doc.add_paragraph(
    "The pattern is clear: the manufacturer patched the most dangerous system-level commands "
    "(reboot, reset, WiFi injection) but left the control plane completely open. This is "
    "because adding authentication to setPilot would require changes to the mobile app and "
    "the pairing process - a much larger engineering effort than simply blocking a few methods."
)

doc.add_heading('6.3. Proposed Solutions', level=2)

add_paragraph("For the manufacturer (Signify/WiZ):", bold=True)

doc.add_paragraph(
    "1. Authentication: Implement a shared-secret authentication system. During initial "
    "setup, the user pairs their phone with the bulb (e.g., by pressing a button on the bulb "
    "within 30 seconds). After pairing, all commands must include an HMAC signature to prove "
    "they come from an authorized controller. This would prevent all six vulnerabilities."
)
doc.add_paragraph(
    "2. Rate limiting: Even with authentication, the bulb should limit state changes to "
    "a maximum of 2-3 per second. This prevents the strobe attack and reduces the impact "
    "of any future authentication bypass. A simple counter that rejects commands arriving "
    "faster than 300 ms apart would suffice."
)
doc.add_paragraph(
    "3. Command prioritization: If multiple controllers send conflicting commands, "
    "give priority to the primary (owner) controller. This prevents lockout even if "
    "an attacker somehow obtains valid credentials."
)
doc.add_paragraph(
    "4. Response authentication: Do not respond to queries unless the requester proves "
    "they are authorized. This prevents both information disclosure and amplification attacks."
)
doc.add_paragraph(
    "5. Input validation: Reject pulse parameters that would produce visible flicker above "
    "3 Hz. Enforce maximum delta values and minimum durations in the firmware."
)

doc.add_paragraph()
add_paragraph("For end users (what you can do today):", bold=True)

doc.add_paragraph(
    "1. Network isolation: Put IoT devices on a separate WiFi network or VLAN. If your "
    "router supports it, create a 'smart home' network that cannot communicate with your "
    "main devices. This prevents a compromised laptop from attacking the bulbs."
)
doc.add_paragraph(
    "2. Strong WiFi security: Use WPA3 if available, or WPA2 with a strong password. "
    "The attack requires network access, so keeping unauthorized devices off the WiFi "
    "is the most effective defense."
)
doc.add_paragraph(
    "3. Monitor your network: Unusual amounts of UDP traffic to port 38899 may indicate "
    "an attack. Some routers can alert on traffic anomalies."
)
doc.add_paragraph(
    "4. Awareness: Understand that anyone on your WiFi (guests, Airbnb visitors, a "
    "compromised device) has full control over your WiZ lights. Decide if that risk "
    "is acceptable for your situation."
)

add_page_break()

# ============================================================
# CHAPTER 7: CONCLUSIONS
# ============================================================
doc.add_heading('7. Conclusions', level=1)

doc.add_paragraph(
    "This project performed a practical security assessment of the Philips WiZ smart light "
    "bulb (firmware 1.37.0). Six vulnerabilities were identified, demonstrated with working "
    "exploit scripts, and measured quantitatively."
)

doc.add_paragraph(
    "The main findings are:"
)

doc.add_paragraph(
    "1. The root cause of all vulnerabilities is the complete lack of authentication in the "
    "WiZ UDP protocol. Any device on the local network can control any WiZ bulb without "
    "any credentials. This is a design-level flaw, not a bug - the protocol simply was not "
    "built with security in mind."
)

doc.add_paragraph(
    "2. The most impactful attack is the device lockout: by flooding 200+ OFF commands per "
    "second, an attacker prevents the legitimate user from controlling their own light. The "
    "attack uses only 3 KB/s of bandwidth and can run indefinitely. Normal control resumes "
    "only when the attacker chooses to stop."
)

doc.add_paragraph(
    "3. The strobe attack poses a physical safety risk. Achieving flicker frequencies in the "
    "3-30 Hz epilepsy danger range is trivial with no rate limiting on the protocol."
)

doc.add_paragraph(
    "4. The amplification vulnerability (up to 10.8x) means WiZ bulbs could potentially be "
    "used as part of DDoS attacks against third parties on the internet."
)

doc.add_paragraph(
    "5. Firmware 1.37.0 has patched some historical attacks (reboot, reset, WiFi config) but "
    "the fundamental vulnerability remains because adding authentication would require "
    "significant protocol and app redesign."
)

doc.add_paragraph(
    "6. All attacks are implementable with basic Python programming using only standard "
    "library functions. No specialized hardware or tools are needed. This low barrier to "
    "exploitation makes the vulnerabilities particularly concerning."
)

doc.add_paragraph()
doc.add_paragraph(
    "The broader lesson for IoT security is clear: authentication and rate limiting must be "
    "part of the initial protocol design, not an afterthought. Once millions of devices are "
    "deployed with an insecure protocol, fixing the architecture becomes extremely difficult "
    "without breaking backward compatibility. The WiZ case illustrates this perfectly - the "
    "manufacturer can patch individual methods, but cannot add authentication without "
    "redesigning the entire system."
)

add_page_break()

# ============================================================
# BIBLIOGRAPHY
# ============================================================
doc.add_heading('Bibliography', level=1)

references = [
    "[1] OWASP, \"Internet of Things (IoT) Top 10,\" OWASP Foundation, 2018. "
    "[Online]. Available: https://owasp.org/www-project-internet-of-things/",

    "[2] Signify N.V., \"WiZ Connected - Smart Lighting Platform,\" Product Documentation, 2024.",

    "[3] S. Kolias, G. Kambourakis, A. Stavrou, and J. Voas, \"DDoS in the IoT: "
    "Mirai and Other Botnets,\" IEEE Computer, vol. 50, no. 7, pp. 80-84, 2017.",

    "[4] sbidy, \"pywizlight - Python connector for WiZ light bulbs,\" GitHub repository. "
    "[Online]. Available: https://github.com/sbidy/pywizlight",

    "[5] E. Ronen, A. Shamir, A. Weingarten, and C. O'Flynn, \"IoT Goes Nuclear: "
    "Creating a ZigBee Chain Reaction,\" IEEE Symposium on Security and Privacy, 2017.",

    "[6] NIST, \"Special Publication 800-183: Networks of Things,\" "
    "National Institute of Standards and Technology, 2016.",

    "[7] R. Harding, G. Kastner, et al., \"Photic- and Pattern-induced Seizures: "
    "A Review for the Epilepsy Foundation of America,\" Epilepsia, vol. 46, no. 9, 2005.",

    "[8] US-CERT, \"UDP-Based Amplification Attacks,\" Alert TA14-017A, "
    "Cybersecurity and Infrastructure Security Agency, 2014.",

    "[9] A. Cui and S. J. Stolfo, \"A Quantitative Analysis of the Insecurity of "
    "Embedded Network Devices,\" Annual Computer Security Applications Conference, 2010.",

    "[10] Krebs on Security, \"Who Makes the IoT Things Under Attack?,\" "
    "KrebsOnSecurity.com, 2016. [Online]. Available: https://krebsonsecurity.com/",
]

for ref in references:
    p = doc.add_paragraph(ref)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)

# ============================================================
# SAVE DOCUMENT
# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "WiZ_Security_Assessment.docx")
doc.save(output_path)
print(f"Document saved: {output_path}")
print(f"Chapters: 7 + bibliography")
print(f"Vulnerabilities documented: 6 (2 Critical, 2 High, 2 Medium)")
print(f"Scripts included: 8")
