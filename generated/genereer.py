#!/usr/bin/env python3
"""Sfeerbeelden HumAIn via fal.ai, Nano Banana Pro (text-to-image).

Alleen text-to-image: er gaat nooit een bestaand beeld mee als input.
Gebruik:  FAL_KEY=... python3 generated/genereer.py 1 3 10
          FAL_KEY=... python3 generated/genereer.py 2 4 5 ...   (de rest, na akkoord)
Opties:   --varianten 2   --resolutie 4K   --opnieuw (overschrijf bestaande)
Logt elke aanroep in generated/log.csv (voor de kostenteller).
"""
import argparse, csv, datetime, json, os, sys, time, urllib.error, urllib.request
from pathlib import Path

MODEL = "fal-ai/nano-banana-pro"
URL = f"https://fal.run/{MODEL}"
PRIJS = {"1K": 0.15, "2K": 0.15, "4K": 0.30}  # USD per beeld, fal.ai modelpagina 2026-12-17
MAP = Path(__file__).resolve().parent

STIJL = (
    "Real candid editorial photograph, not an illustration, not a drawing, not 3D render. "
    "Shot on a full-frame camera with a 35–85mm lens at f/2–2.8, natural skin texture, real fabric, "
    "shallow depth of field with soft bokeh. Bright modern Dutch workplace, soft natural daylight from "
    "large windows, airy white and light-oak interiors with plants and glass. Business-casual clothing "
    "in navy, white, sage green and soft blue. Warm, optimistic, trustworthy mood, people genuinely "
    "engaged, not posing. Diverse professionals aged 30 to 55. Premium stock-photo quality. No text, "
    "no readable writing on screens or paper, no logos, no brand names, no watermark."
)

# nr: (Webflow-bestandsnaam, verhouding van het huidige asset, scèneprompt)
SCENES = {
    1: ("photo-hero-expert", "4:5", "A woman in her mid-forties with short silver-blonde hair and a navy blazer over a white top, standing in front of a plain seamless soft-white studio backdrop lit by soft daylight, looking up and to the left with a hopeful, confident smile. Three-quarter view, framed from the waist up: her head sits in the upper third, her shoulders fill most of the frame width and her body continues off the bottom edge of the frame. Nothing behind her: no other people, no furniture, no plants, no windows. Clean edges around her hair and shoulders, so she can be cut out."),
    2: ("photo-expert", "2:3", "A project planner in his early thirties with dark curly hair and round glasses, light grey shirt, holding a coffee mug and leaning against a light-oak desk in a bright office, relaxed smile towards the camera. Chest-up portrait."),
    3: ("stage-slider-photo", "2:3", "Head-and-shoulders portrait of a man in his forties with short dark hair and a neatly trimmed beard, light grey blazer over a white t-shirt, in front of a plain seamless soft-white studio backdrop lit by soft daylight from the right. He looks off to the right, calm and thoughtful, with a faint smile. Centred in the frame, the top of his head at about one third from the top, his shoulders filling the frame width and running off the bottom edge. Nothing behind him: no other people, no furniture, no plants, no windows. Clean edges around his hair and shoulders, so he can be cut out."),
    4: ("split-content-candidates", "3:2", "A relaxed one-on-one conversation at a small round table in a café-style corner of an office. A recruiter, a woman in her thirties with a dark ponytail, takes notes on a tablet. The candidate, a man in his late thirties in a sage-green sweater, is smiling and talking. Coffee cups on the table, shot over the recruiter's shoulder."),
    5: ("split-content-practitioners", "3:2", "Two engineers reviewing a large technical drawing spread across a table in a bright project office. A woman in a navy shirt points at the drawing with a pen. An older man with reading glasses leans in. Rolled-up plans and a closed plain grey laptop with a blank lid (no logo) beside them, shot from a slightly elevated angle. Any paper, drawing, whiteboard or screen shows only shapes, lines and coloured bars: no title, no words, no letters and no numbers anywhere."),
    6: ("split-content-how-it-works-recruiter", "3:2", "A female recruiter in her thirties with dark hair in a low bun and a cream blouse, seated at a light-oak desk, writing in a paper notebook while glancing at a laptop, daylight from the left. Focused and friendly. Medium shot from the side."),
    7: ("split-content-about-boardroom", "3:2", "A team of four in an open meeting area with a long oak table in late-afternoon golden light. One person stands at a whiteboard sketching a simple timeline with boxes and arrows, no readable words. The others sit and listen, one laughing. Shot from the side at eye level. Any paper, drawing, whiteboard or screen shows only shapes, lines and coloured bars: no title, no words, no letters and no numbers anywhere."),
    8: ("split-controls-dashboard-meeting", "3:2", "A man and a woman, both project controls specialists, standing in front of a large wall-mounted screen with colourful abstract charts and a Gantt-style bar chart (no readable text), discussing, the woman gesturing at the screen. Meeting room with sage-green acoustic wall panels. Any paper, drawing, whiteboard or screen shows only shapes, lines and coloured bars: no title, no words, no letters and no numbers anywhere."),
    9: ("cta-split-colleagues", "3:2", "Two colleagues walking side by side through a bright office corridor mid-conversation, one carrying a closed laptop, both smiling. Slight natural motion, shot from the front at a three-quarter angle."),
    10: ("careers-team", "3:2", "Four colleagues of mixed ages around a standing table. An older man with grey hair points at a printed project schedule that shows only coloured horizontal bars and grid lines, with no title, no words and no letters anywhere on the paper, a young woman with braids laughs, two others lean in. Genuine teamwork and warmth, shot with a 35mm lens from a slightly elevated three-quarter angle."),
    11: ("discipline-cost-engineer", "3:2", "A cost engineer, a man in his forties with rolled-up shirt sleeves, at a desk with printed spreadsheets and a calculator, studying a large monitor with abstract bar charts (no readable text). Side view, concentrated. Any paper, drawing, whiteboard or screen shows only shapes, lines and coloured bars: no title, no words, no letters and no numbers anywhere."),
    12: ("discipline-project-controls-manager", "3:2", "A project controls manager, a woman in her fifties with short grey hair, white hard hat and high-visibility vest over a dark blazer, standing on a viewing platform at a large infrastructure construction site, holding a tablet. Cranes and concrete structures softly blurred behind her."),
    13: ("discipline-reporting-dashboard", "3:2", "A reporting analyst, a young Black man with short hair and headphones around his neck, working on a laptop showing colourful abstract dashboard graphs (no readable text), warm early-evening light in a quiet office, a slight satisfied smile. Any paper, drawing, whiteboard or screen shows only shapes, lines and coloured bars: no title, no words, no letters and no numbers anywhere."),
    14: ("case-sample-1", "3:2", "A woman in her thirties with glasses and a denim shirt in a temporary site office of an infrastructure project, smiling towards the camera, site plans pinned to the wall behind her, softly blurred. Chest-up."),
    15: ("case-sample-2", "3:2", "A man in his fifties with grey hair and a navy sweater laughing during a meeting, coffee cups and documents blurred in the foreground, colleagues partly visible at the edge of the frame."),
    16: ("case-sample-3", "3:2", "A female process engineer in her thirties in navy work overalls, safety glasses pushed up on her head, walking along a steel walkway in an industrial plant with pipes and tanks, holding a tablet and looking ahead. Daylight through high windows."),
    17: ("values-grid-meeting", "3:2", "A woman in her forties with tied-back dark hair and a teal top, smiling while listening in a bright meeting, hand on her chin, colleagues blurred in the foreground."),
}


def genereer(prompt, verhouding, resolutie, key):
    body = json.dumps({
        "prompt": prompt, "num_images": 1, "aspect_ratio": verhouding,
        "resolution": resolutie, "output_format": "png",
    }).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": f"Key {key}", "Content-Type": "application/json",
        "Accept": "application/json", "User-Agent": "humain-images/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:500]
        raise RuntimeError(f"HTTP {e.code}: {detail}") from None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nummers", nargs="+", type=int)
    ap.add_argument("--varianten", type=int, default=2)
    ap.add_argument("--resolutie", default="4K", choices=PRIJS)
    ap.add_argument("--opnieuw", action="store_true")
    a = ap.parse_args()
    key = os.environ.get("FAL_KEY")
    env = MAP.parent / ".env"  # projectmap, staat in .gitignore
    if not key and env.exists():
        for regel in env.read_text().splitlines():
            if regel.strip().startswith("FAL_KEY="):
                key = regel.split("=", 1)[1].strip().strip("'\"")
    if not key:
        sys.exit("FAL_KEY ontbreekt: zet hem in .env in de projectmap.")
    log = MAP / "log.csv"
    nieuw = not log.exists()
    with log.open("a", newline="") as f:
        w = csv.writer(f)
        if nieuw:
            w.writerow(["tijd", "nr", "bestand", "verhouding", "resolutie", "breedte", "hoogte", "kosten_usd", "status"])
        for nr in a.nummers:
            naam, verh, scene = SCENES[nr]
            for v in range(1, a.varianten + 1):
                doel = MAP / f"{naam}_v{v}.png"
                if doel.exists() and not a.opnieuw:
                    print(f"overgeslagen (bestaat): {doel.name}")
                    continue
                t = datetime.datetime.now().isoformat(timespec="seconds")
                try:
                    res = genereer(f"{STIJL}\n\n{scene}", verh, a.resolutie, key)
                    img = res["images"][0]
                    urllib.request.urlretrieve(img["url"], doel)
                    w.writerow([t, nr, doel.name, verh, a.resolutie, img.get("width"), img.get("height"), PRIJS[a.resolutie], "ok"])
                    print(f"ok: {doel.name}")
                except Exception as e:  # noqa: BLE001
                    w.writerow([t, nr, doel.name, verh, a.resolutie, "", "", "", f"fout: {e}"])
                    print(f"FOUT {doel.name}: {e}")
                    if "HTTP 401" in str(e) or "HTTP 403" in str(e):
                        sys.exit("Gestopt: fal weigert de sleutel of het account, zie de melding hierboven.")
                f.flush()
                time.sleep(1)


if __name__ == "__main__":
    main()
