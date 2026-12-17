"""Zet de previews als data-URI in overzicht.html, zodat het één los deelbaar bestand is."""
import base64, json, re
from pathlib import Path
d = Path(__file__).resolve().parent
html = (d / "overzicht.html").read_text()
imgs = {}
for p in sorted((d / "preview").iterdir()):
    mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    imgs[f"preview/{p.name}"] = f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()
blok = "<script id=\"img-data\">const IMG = " + json.dumps(imgs) + ";</script>\n"
html = re.sub(r'<script id="img-data">.*?</script>\n', "", html, flags=re.S)
html = html.replace("<script>\nconst BEELDEN", blok + "<script>\nconst BEELDEN", 1)
(d / "overzicht.html").write_text(html)
print(f"{len(imgs)} beelden ingesloten, {len(html)//1024} KB")
