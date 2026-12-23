#!/usr/bin/env python3
"""Portfolio site generator. Edit the text below, then run:  python3 build.py

Photos are placeholders: ("2a", "description"). To drop in a real photo,
save it as photos/2a.jpg and rebuild; it replaces the placeholder box.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "Gabriel Schoene"
EMAIL = "gabemschoene@gmail.com"
shots = []  # every placeholder, collected for PHOTOS.md


def pic(code, desc, page, cls=""):
    shots.append((code, desc, page))
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (ROOT / "photos" / f"{code}.{ext}").exists():
            up = "../" if "/" in page else ""
            return f'<img class="pic {cls}" src="{up}photos/{code}.{ext}" alt="{escape(desc)}">'
    return (f'<div class="pic ph {cls}" role="img" aria-label="{escape(desc)}">'
            f'<b>pic {code}</b><span>{escape(desc)}</span></div>')


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def stats(items):
    return '<div class="stats">' + "".join(
        f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in items) + "</div>"


def shell(path, title, body, accent=""):
    up = "../" if "/" in path else ""
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{escape(title)}</title>
<link rel="stylesheet" href="{up}style.css">
</head>
<body class="{accent}">
<header class="top"><a class="brand" href="{up}index.html">{NAME}</a>
<nav><a href="{up}index.html#fsae">Formula SAE</a><a href="{up}index.html#field">Field AI</a><a href="{up}index.html#virtus">Virtus</a></nav></header>
<main>
{body}
</main>
<footer><a href="mailto:{EMAIL}">{EMAIL}</a><span>B.S. Electrical Engineering, UC Irvine, 2026</span></footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(exist_ok=True)
    out.write_text(html)


# ---------------------------------------------------------------- home: cards
CARDS = [
    ("fsae", "Anteater Electric Racing", "Formula SAE Electric · 2023–2026",
     ("1b", "The finished race car with the electrical team, at Michigan"),
     "As Chief Electrical Engineer I rebuilt the team and led the car's electrical system, from the accumulator to the safety and high-voltage boards. We took UCI's first EV to FSAE Michigan and earned the program's first podium at the 2024 SoCal Shootout."),
    ("field", "Field AI", "Hardware Engineering Intern · 2025–2026",
     ("1c", "A robot with a payload you built, outdoors during testing"),
     "I designed, debugged and repaired hardware for robotics payloads and supported them through testing and deployment. Highlights include taking GPS covariance from 30+ m to under 1 m and designing the Shore Power bench supply (about 15 units deployed)."),
    ("virtus", "Virtus Maritime", "Electrical Engineer · 2026–present",
     ("1d", "Spread of the Virtus PCBs laid out together"),
     "I design the electronics for unmanned surface vessels, from PCB and sheet-metal enclosure through assembly, test and install. In my first stretch I designed, built and validated 16 PCB layouts in 8 weeks."),
]

# ---------------------------------------------------------------- project pages
# (slug, chapter, title, one-liner, stats, [(heading, html)], [pics])
P = []


def project(slug, chapter, title, lede, sections, pics, facts=()):
    P.append(dict(slug=slug, chapter=chapter, title=title, lede=lede,
                  sections=sections, pics=pics, facts=facts))


# ---- Formula SAE
project("safety-board", "fsae", "Safety Board",
        "Four systems consolidated onto one 4-layer PCB when a late chassis change shrank the space for electronics.",
        [("The problem", "<p>The chassis had to change to pass the FSAE template check, which left far less room for electronics. Brake system plausibility (BSPD), fault latching, tractive system status lights (TSSI) and power distribution needed to become one board.</p>"),
         ("What I did", ul(["Consolidated 170 components into a single 4-layer board in a 1-week design cycle.",
                            "Separated power-return ground from the quiet input ground to reject ground shifts from downstream loads.",
                            "Gave the BSPD current sensor its own LDO, away from the noisy 5 V telemetry rail.",
                            "Fused every subcircuit and silkscreened fuse ratings and pinouts, so faults can be bisected trackside without a schematic.",
                            "Keyed the shutdown-circuit connectors so a miswire can't bypass it, with one connector per bulkhead."]))],
        [("2b", "Assembled Safety Board, top view"), ("2c", "The old separate boards next to the new single board"), ("2d", "Safety Board installed in the car")],
        [("67%", "less board area"), ("170", "components"), ("1 week", "design cycle")])

project("hv-board", "fsae", "High Voltage Board",
        "Precharge, ready-to-move, CAN splices and the fuse block merged into one board.",
        [("What I did", ul(["Consolidated the precharge controller, ready-to-move board, 5 CAN splices and the LV fuse block into one 150-component, 2-layer board.",
                            "Cut voltage-sense noise from 60 Vpp to 3 Vpp through part selection and routing.",
                            "Added TVS protection on CAN, which ended the prior season's recurring CAN failures.",
                            "Keyed the HV and LV connectors so they can't be swapped."])),
         ("Fixed at competition: leakage rule", "<p>We failed a new limit on leakage between the accumulator poles. I reworked the sense dividers to a higher resistance, which the low-bias op-amp I had chosen could handle without losing accuracy, and passed re-inspection the same day.</p>"),
         ("Fixed at competition: precharge brownout", "<p>Using the board's onboard voltage sensing, I traced a brownout during precharge to voltage drop across an interlock. Raising the LV bus from 12 V to 14 V restored the headroom and the car ran.</p>")],
        [("2e", "Assembled High Voltage Board"), ("2f", "HV enclosure open, showing wiring"), ("2g", "Scope or log capture of sense noise, before and after")],
        [("56%", "smaller"), ("7 → 2", "inline fuses"), ("60 → 3 Vpp", "sense noise")])

project("retrofit", "fsae", "48 V to 80 V Retrofit",
        "The pack and rewire that got the program its first podium: 2nd place at the 2024 SoCal Shootout.",
        [("What I did", ul(["Reverse engineered an undocumented vehicle and rewired large portions of it.",
                            "Owned the migration from the OEM 48 V pack to an 80 V pack, with an Orion BMS 2.",
                            "Designed, prototyped and tested the latch board, then integrated it.",
                            "Designed and printed enclosures for the electronics and safety interlocks."]))],
        [("2h", "Car during the retrofit, wiring exposed"), ("2i", "80 V accumulator"), ("2j", "Podium at SoCal Shootout")],
        [("48 → 80 V", "pack voltage"), ("2nd", "SoCal Shootout 2024")])

project("custom-bms", "fsae", "Custom BMS Prototype",
        "A 4-layer battery management prototype built around the TI BQ79616.",
        [("What I did", ul(["Designed the schematic and 4-layer layout.", "Hand-soldered the prototype."])),
         ("To workshop", "<p><em>Add: why a custom BMS, how far bring-up got, what you learned.</em></p>")],
        [("2k", "Hand-soldered BMS prototype, close up"), ("2l", "KiCad layout screenshot")])

# ---- Field AI
project("shore-power", "field", "Shore Power",
        "A benchtop supply that powers a robot payload and connects it to Ethernet, designed end to end.",
        [("What I did", ul(["Designed the PCB, the 3D-printed enclosure and the cable harness.",
                            "Designed for assembly by technicians without specialist training.",
                            "Argued for printing the enclosure over buying one. When the board needed its connectors flipped, the fix was a reprint instead of a scrapped bulk order.",
                            "Iterated as requests came in: USB-C output for laptops and 12 V gear, and a relay for automated power cycling."]))],
        [("3b", "Finished Shore Power box, front panel"), ("3c", "Inside of the box showing board and harness"), ("3d", "Several units lined up")],
        [("~15", "units deployed"), ("End to end", "PCB, enclosure, harness")])

project("gps", "field", "GPS / GNSS Performance",
        "Taking reported GNSS covariance from 30+ m to consistently under 1 m.",
        [("The problem", "<p>Customer missions depended on GPS waypoint navigation, and the payloads couldn't hold a usable fix.</p>"),
         ("What I did", ul(["Traced the interference to EMI from USB 3.x cameras.",
                            "Tested antennas, ground planes, shield placement and grounding approaches quickly to find what mattered.",
                            "Fabricated shielding and ground planes and improved the chassis grounding with a star strategy.",
                            "Turned the prototype into a repeatable retrofit and built 4 GPS payloads, 1–2 per week. All met the sub-1 m requirement."]))],
        [("3e", "Payload with GPS antenna and shielding installed"), ("3f", "Shielding and ground plane parts, close up"), ("3g", "Covariance plot, before and after"), ("3h", "Outdoor GPS test setup")],
        [("30+ m", "before"), ("<1 m", "after"), ("4", "payloads")])

project("lidar-noise", "field", "LiDAR Noise Investigation",
        "The software team suspected electrical noise on the power bus. Measurements showed otherwise.",
        [("The hypothesis", "<p>Noisy LiDAR data was being blamed on power.</p>"),
         ("The test", "<p>I captured the noise on the power bus and compared it against the LiDAR behavior.</p><p><em>To workshop: scope setup, probe points, operating conditions and measured levels.</em></p>"),
         ("The result", ul(["The LiDAR noise was not caused by the electrical supply.",
                            "Point-cloud noise came from vibration while walking.",
                            "Ghost points came from dirt on the lens and objects too close to it."]))],
        [("3i", "Scope capture of bus noise, robot idle"), ("3j", "Scope capture of bus noise, robot walking"), ("3k", "Probing setup on the payload"), ("3l", "Point cloud showing ghost points")])

# ---- Virtus: system project
project("actuator-box", "virtus", "Actuator Control Assembly",
        "Drive-by-wire steering, bucket and throttle, owned from CAD to vessel install.",
        [("Design", ul(["SolidWorks enclosure and actuator mounts: 26 custom parts (22 sheet metal, 4 printed).",
                        'Control PCB (<a href="vibe-board.html">actuator breakout board</a>).',
                        "Fixed a high idle with a spring coupler, so the throttle returns fully to zero without forcing the linkage."])),
         ("Build", ul(["Bent the sheet metal on the press brake.", "Crimped Mini-Fit Jr and built the harness.",
                       "Assembled the enclosure, calibrated all three actuators and installed it on the vessel."])),
         ("Test", "<p>I wrote a Python burn-in tool that drives the box over CAN (DroneCAN), sweeping each actuator and cycling both relays. It also has a mode that plays “Never Gonna Give You Up” on the actuators.</p>")],
        [("4b", "Actuator box with lid off"), ("4c", "Press brake bending an enclosure part"), ("4d", "Throttle spring coupler, close up"), ("4e", "Burn-in tool screenshot"), ("4f", "Box installed on the vessel")],
        [("26", "custom parts"), ("3", "actuators"), ("2", "relays")])

# ---- Virtus: one page per PCB  (slug, title, layers, size, lede, bullets)
PCBS = [
    ("charger", "6S Li-ion Charger", "4", "75 × 53 mm", "LT8390 four-switch buck-boost drone battery charger.",
     ["18–32 V in, 25.2 V / 2 A CC-CV, 300 kHz.", "Blank schematic to fab in about 2 days.", "Hand-soldered the controller and validated gate and drain-source ringing on the scope."]),
    ("bms", "6S BMS / Balance Board", "2", "52 × 47 mm", "Cell protection and balancing for a 6S pack.",
     ["Two stacked BQ77915 protectors.", "Ideal-diode charge path.", "Plugs onto the charger. Blank schematic to fab in about 2 days."]),
    ("fc-input", "Flight Controller Input Module", "4", "121 × 54 mm", "Four flight-controller boards consolidated into one.",
     ["M12 bulkheads, dual isolated DC-DC, isolated RS-232 and an isolated CAN repeater.", "Reused proven routed layouts to get it to fab quickly.", "Removed three boards, their harnesses and a converter mount."]),
    ("vibe-board", "Actuator Breakout Board", "2", "71 × 77 mm", "Three actuators and two relays behind a CAN node.",
     ["Two relays with MOSFET drivers for ignition and start/stop.", "Reused as the hatch controller by swapping one header to mirror the pinout, so both share a harness design.", 'Used in the <a href="actuator-box.html">actuator control assembly</a>.']),
    ("ins-breakout", "Inertial Navigation Breakout", "2", "52 × 72 mm", "Replaced a hand-spliced INS harness with a potted breakout board.",
     ["M12 Ethernet and RS-232, Deutsch power input, terminal blocks.", "V2 shrank the board, removed a terminal block and added wire colors to the silkscreen."]),
    ("can-isolator", "Isolated CAN Repeater", "4", "38 × 20 mm", "Port of TI's TIDA-01487 reference design.",
     ["Ported from Altium to KiCad.", "ISO7721 digital isolator with two CAN transceivers."]),
    ("fuse-boards", "Fuse Boards (4 / 6 / 8 port)", "2", "up to 287 × 97 mm", "Power distribution in three sizes (three layouts).",
     ["Blade fuses with blown / OK LEDs and Deutsch outputs.", "Caught an LED polarity error shared by all three, fixed it at the source part and added an automated check to the fab export."]),
    ("fc-power", "Flight Controller Power Input", "2", "36 × 82 mm", "Isolated DC-DC power input for the flight controller.",
     ["Two isolated DC-DC converters.", 'Later absorbed into the <a href="fc-input.html">input module</a>.']),
    ("fc-bulkheads", "Flight Controller Bulkheads", "2", "29 × 67 mm", "M12 bulkhead breakout for the flight controller.",
     ["M12 connector breakout.", 'Later absorbed into the <a href="fc-input.html">input module</a>.']),
    ("rs232-isolated", "Isolated RS-232 to TTL", "2", "35 × 21 mm", "Isolated serial converter for the flight-controller box.",
     ["ADM3251E isolated transceiver with integrated isolated power."]),
    ("rs232", "RS-232 to TTL", "2", "31 × 21 mm", "Non-isolated serial converter, my first board at Virtus.",
     ["MAX3243 transceiver.", "Designed in 2 days."]),
    ("battery-adapter", "Magnetic Battery Adapter", "2", "21 × 7 mm", "A tiny magnetic-connector adapter for 6S batteries.",
     ["Designed in one evening.", "Includes a potting boot."]),
    ("tx-splitter", "TX Module Splitter", "2", "50 × 56 mm", "Splitter for an RC transmitter module (not deployed).",
     ["Layout revision, working from a colleague's schematic."]),
    ("tx-adapter", "TX Module Adapter", "4", "17 × 21 mm", "Very small buffer adapter for an RC transmitter module (not deployed).",
     ["Layout revision, working from a colleague's schematic."]),
]
for n, (slug, title, layers, size, lede, bullets) in enumerate(PCBS):
    a, b = f"5-{n + 1}a", f"5-{n + 1}b"
    project(slug, "virtus", title, lede,
            [("Highlights", ul(bullets)), ("To workshop", "<p><em>Add: the requirement, a design decision worth explaining, and how bring-up went.</em></p>")],
            [(a, f"{title}: assembled board, or KiCad 3D render"), (b, f"{title}: in its enclosure or in use")],
            [(layers, "layers"), (size, "outline")])


# ---------------------------------------------------------------- chapters
def tile(slug):
    p = next(x for x in P if x["slug"] == slug)
    return (f'<a class="tile" href="projects/{slug}.html"><h4>{p["title"]}</h4>'
            f'<p>{p["lede"]}</p><span>View project →</span></a>')


def tiles(*slugs):
    return '<div class="tiles">' + "".join(tile(s) for s in slugs) + "</div>"


def note(title, html):
    return f'<div class="note"><h4>{title}</h4>{html}</div>'


def chapter(cid, title, meta, intro, banner, body):
    return (f'<section class="chapter {cid}" id="{cid}"><p class="meta">{meta}</p><h2>{title}</h2>'
            f'<p class="intro">{intro}</p>{pic(*banner, "index.html", "wide")}{body}</section>')


def home():
    cards = ""
    for cid, title, meta, shot, hover in CARDS:
        cards += (f'<a class="card {cid}" href="#{cid}"><div class="shot">{pic(*shot, "index.html")}'
                  f'<div class="over"><p>{hover}</p></div></div><h3>{title}</h3><p class="meta">{meta}</p></a>')

    hero = f"""<section class="hero">
<div><h1>{NAME}</h1>
<p>Electrical engineer. PCB design, power electronics, test and hardware integration, from schematic to installed hardware.</p>
<p class="hint">Pick a chapter below.</p></div>
{pic("1a", "You: a portrait, ideally at a bench or with hardware", "index.html", "portrait")}
</section>
<div class="cards">{cards}</div>"""

    fsae = chapter(
        "fsae", "Anteater Electric Racing", "Chief Electrical Engineer · UC Irvine Formula SAE Electric · Sep 2023 – Jun 2026",
        "I started as a general member and became Chief Electrical Engineer. I rebuilt the electrical team and led the car's electrical system through two competition seasons.",
        ("2a", "The electrical team with the car"),
        stats([("4 → 15+", "electrical team members"), ("1st", "UCI EV at FSAE Michigan"), ("2nd", "place, 2024 SoCal Shootout"), ("2", "Michigan tech stickers")])
        + ul(["Rebuilt the team and taught EV architecture, HV/LV systems and PCB design.",
              "Wrote the program's first Electrical Systems Form; the judge's feedback was “well executed.”",
              "Passed battery tech at Michigan, where an inspector called ours the “best Orion-based battery.”",
              "Moved PCB work to GitHub with KiCad as the BOM source, which cut ordering errors.",
              "Also designed a charger board that let general members build the charging cart, and mentored a mechanical engineer through their first PCB."])
        + "<h3>Projects</h3>" + tiles("safety-board", "hv-board", "retrofit", "custom-bms"))

    field = chapter(
        "field", "Field AI", "Hardware Engineering Intern · Jan 2025 – Jul 2026",
        "Robotics payload hardware: new design, root-cause testing, fast prototypes, and keeping production and deployments moving.",
        ("3a", "Robot and payload in the field"),
        stats([("30+ m → <1 m", "GNSS covariance"), ("10+", "boards recovered (~$15K)"), ("~15", "Shore Power units")])
        + "<h3>Design</h3>" + tiles("shore-power")
        + "<h3>Testing, validation and rapid prototyping</h3>" + tiles("gps", "lidar-noise")
        + '<div class="notes">'
        + note("Root-cause testing", ul([
            "Traced robot-dog shutdowns, blamed on current spikes, to overtemperature on an internal sensor not exposed to the user.",
            "Ruled out battery and BMS faults by measuring sag under load; validated thermals with CPU burn-in.",
            "Found that a substitute fan overdrew a microcontroller GPIO, and drove its PWM from a spare 5 V output before units shipped."]))
        + note("Rapid prototyping", "<p>Collected requirements and repackaged payload electronics into a humanoid backpack form factor, shipped to the stakeholder in under a week.</p>")
        + note("PDB debugging and repair", "<p>Component-level diagnosis and rework on the power distribution board: torn traces, connectors soldered directly to pins, a 64-pin Tiva microcontroller replacement and firmware reflashing. This kept builds moving while replacement boards were scarce.</p>")
        + note("Manufacturing", "<p>Built and tuned payloads, crimped and assembled harnesses, and tracked parts in InvenTree. Debugged payloads over SSH on Linux.</p>")
        + note("Deployment and field support", "<p>Supported the deployment team with on-site customer support and off-road autonomy testing: mounted a PTZ camera, drove chase and recovery, maintained test vehicles and outfitted the test trailer.</p>")
        + "</div>"
        + '<div class="gallery">' + pic("3m", "PDB rework under magnification", "index.html") + pic("3n", "Humanoid backpack payload", "index.html")
        + pic("3o", "On site supporting a deployment", "index.html") + "</div>")

    pcb_tiles = "".join(
        f'<a class="tile small" href="projects/{s}.html"><h4>{t}</h4><p>{layers} layers · {size}</p></a>'
        for s, t, layers, size, *_ in PCBS)
    virtus = chapter(
        "virtus", "Virtus Maritime", "Electrical Engineer · Aug 2026 – present",
        "Electronics for unmanned surface vessels: power, sensing, communications, isolation and actuation, designed and built in house.",
        ("4a", "Electronics installed on a vessel"),
        stats([("16", "PCB layouts in 8 weeks"), ("~380", "components"), ("147", "parts in company library")])
        + "<h3>System build</h3>" + tiles("actuator-box")
        + f'<h3>PCBs</h3><div class="tiles dense">{pcb_tiles}</div>'
        + '<div class="notes">'
        + note("Sheet metal and enclosures", "<p>Designed bent sheet-metal enclosures in SolidWorks and manufactured parts on the press brake, including the actuator, navigation and compute enclosures.</p>")
        + note("Assembly", "<p>PCB assembly including fine-pitch hand soldering, crimping and harnessing, enclosure assembly, potting and vessel installation. Wrote illustrated assembly guides and used them to train technicians.</p>")
        + note("Validation and test scripts", "<p>Bench bring-up and scope validation of new boards, plus Python test tooling for actuator and relay burn-in over CAN.</p>")
        + "</div>"
        + '<div class="note full"><h4>PCB library and inventory</h4><p>I built the company KiCad library (147 entries with aligned 3D models and internal part numbers), with tooling to import parts and track stock. Choosing a connector also adds its housing and crimps to the BOM. Stock is tracked to the drawer, and the assembly guides highlight which drawer holds each part, so a technician can go from a board to a finished kit without asking.</p></div>'
        + '<div class="gallery">' + pic("4g", "Press brake and freshly bent parts", "index.html") + pic("4h", "Soldering or assembly bench", "index.html")
        + pic("4i", "Labeled inventory drawers", "index.html") + "</div>")

    shell("index.html", f"{NAME} · Electrical Engineering Portfolio", hero + fsae + field + virtus)


def project_pages():
    for p in P:
        path = f"projects/{p['slug']}.html"
        names = {"fsae": "Anteater Electric Racing", "field": "Field AI", "virtus": "Virtus Maritime"}
        pics = [pic(c, d, path) for c, d in p["pics"]]
        body = (f'<article><a class="back" href="../index.html#{p["chapter"]}">← {names[p["chapter"]]}</a>'
                f'<h1>{p["title"]}</h1><p class="intro">{p["lede"]}</p>'
                + (stats(p["facts"]) if p["facts"] else "")
                + pics[0].replace('class="pic', 'class="pic wide', 1)
                + "".join(f"<h3>{h}</h3>{b}" for h, b in p["sections"])
                + (f'<div class="gallery">{"".join(pics[1:])}</div>' if pics[1:] else "")
                + "</article>")
        shell(path, f"{p['title']} · {NAME}", body, p["chapter"])


project_pages()
home()
order = sorted(shots, key=lambda s: (s[0][0], s[2] != "index.html"))
(ROOT / "PHOTOS.md").write_text(
    "# Shot list\n\nSave each photo as `photos/<code>.jpg`, then run `python3 build.py`.\n\n| Code | What to shoot | Page |\n|---|---|---|\n"
    + "".join(f"| {c} | {d} | {p} |\n" for c, d, p in order))
print(f"{len(P)} project pages, {len(shots)} photo placeholders")
