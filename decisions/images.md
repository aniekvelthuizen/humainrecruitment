# Atmosphere images (replacing the Getty look-alikes)

Brief: `~/Downloads/HumAIn-beelden-startprompt.md`. The current images are AI copies of Getty photos, too close to the originals and not licensed (designer Marco van Zomeren, 2026-10-15). New ones are made from text only; no Getty original or current site image is ever used as input.

## 2026-12-17 — Model and settings (Aniek Velthuizen, via Claude)
- fal.ai `fal-ai/nano-banana-pro` (text-to-image; the edit endpoint is never used). Price on the model page that day: $0.15 per image at 1K/2K, $0.30 at 4K.
- Resolution **4K** (highest available, brief asks for at least 2K), PNG, 2 variants per image.
- Prompt = the brief's fixed style prompt + the scene prompt, unchanged per image. Script: `generated/genereer.py`, every call logged in `generated/log.csv`.
- Output in `generated/`, named `<webflow-name>_v1.png` / `_v2.png`. Nothing is uploaded to Webflow without the owner's OK.

## 2026-12-17 — Aspect ratio per image, measured from the current Webflow asset
3:2 for all, except:
- `photo-hero-expert` **4:5** (645 × 807). The current asset is a transparent PNG cut-out on white; Nano Banana has no transparency, so the new one is generated on a soft-white wall and needs cutting out before upload if the hero still expects a cut-out.
- `photo-expert` **2:3** (683 × 1024)
- `stage-slider-photo` **2:3** (644 × 976)

## 2026-12-17 — `values-grid-meeting` not generated
The Values Grid sits only on Example Components; no page frame uses it (`components/values-grid.md`). Per the brief, image 17 is skipped unless the section comes back.

## Not made with AI
Team photos (real photos) and review/testimonial photos (a real person, or none). See the brief.
