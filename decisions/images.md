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

## 2026-12-17 — Hero is a cut-out (owner)
The hero shows a cut-out person on the site's blue gradient, as the current Webflow asset. So image 1 is generated on a plain seamless soft-white studio backdrop (no people, furniture or plants behind her), framed waist-up with her body running off the bottom edge, then cut out locally with Apple Vision (`generated/uitknippen.swift`, nothing uploaded, no cost) to `photo-hero-expert_vN_uitgeknipt.png`. The first try with "lots of negative space" left her small and floating mid-frame; that phrase was dropped from scene 1. The bottom fade on the live hero is assumed to be site CSS, not the image: check before upload.

## 2026-12-17 — Stage slider is a cut-out portrait too (owner)
The current `stage-slider-photo` is a cut-out portrait with the gradient baked into the JPG (purple top, blue, soft pink bottom). The brief's window scene did not match, so scene 3 is now a head-and-shoulders studio portrait of the same man, cut out and put on that gradient with `generated/op_verloop.swift` (11 stops sampled from the current asset every 10 %). The file to upload is `stage-slider-photo_vN_verloop.jpg`. Window versions kept in `generated/oud/`.

## 2026-12-17 — Test round picked (owner)
- `photo-hero-expert`: **v1** → upload `photo-hero-expert_v1_uitgeknipt.png`
- `stage-slider-photo`: **v1** → upload `stage-slider-photo_v1_verloop.jpg` (owner saw a light line in the hair; fixed, see below)
- `careers-team`: **v2**

## 2026-12-17 — Better cut-out edge
Vision's mask is coarse at the hair, so part of the light studio wall stayed inside it: a light line on a dark gradient. `generated/uitknippen.swift` now keeps Vision only for a sure core and a sure outside, and in the band between sets the opacity per pixel from its colour (how close to the wall colour, along the line to the local foreground colour), then removes the wall colour from the edge pixels. Checked on dark hair (stage slider) and light blonde hair on a light wall (hero). Run it with `swift -O` (about 10 s per 4K image).

## 2026-12-17 — Scene 10 tightened
Both first careers-team variants put a fake readable title on the printed schedule (and one a studio umbrella). Scene 10 now asks for a schedule of coloured bars and grid lines only, no title, words or letters. The style prompt is unchanged. The same rule (paper, drawings, whiteboards and screens show only shapes, lines and coloured bars, no title, words, letters or numbers) was added to scenes 5, 7, 8, 11 and 13 before the main run.

## 2026-12-17 — Review page
`generated/overzicht.html`: all variants side by side with a checkbox each and a "copy my choice" button; the hero is shown cut out on the blue gradient. `generated/maak_overzicht.py` embeds the previews so it is one shareable file (not in git, ~4 MB). Locally: the `beelden-overzicht` entry in `.claude/launch.json` serves `generated/` on port 8765.

## 2026-12-17 — Main run (images 2, 4–16) and check
26 generated, 22 passed first time. Redone: practitioners v2 (Apple logo on the laptop, twice; scene 5 now asks for a plain grey laptop with a blank lid), how-it-works-recruiter v2 (odd foreground laptop and person), cost-engineer v2 (spreadsheet UI with titles on screen), reporting-dashboard v2 (dashboard on someone else's screen). Every visible laptop lid was checked for logos. Total for the whole job: 46 images at 4K, $13.80 (fal list price). Rejected images are in `generated/oud/`.

## 2026-12-17 — Main run picked (owner)
2 photo-expert **v2** · 4 candidates **v1** · 5 practitioners **v2** · 7 boardroom **v2** · 8 dashboard-meeting **v1** · 9 cta-colleagues **v1** · 15 case-sample-2 **v1**.
Redo 6, 11, 12, 13, 14 and 16: too many look alike, with many people in the background. They should be closer to the *type* of the current image (one or two people, tighter crop, few or no people behind), while people, clothing, pose and setting stay clearly different from the Getty originals. Scene 6 becomes a man alone with a notebook (owner).

## 2026-12-17 — Second-round picks (owner)
2 photo-expert changed to **v1** · 6 recruiter **v2** · 11 cost-engineer **v1** · 12 project-controls-manager **v2** · 13 reporting **v2** · 14 case-sample-1 **v2**. 16 case-sample-3 redone: she must wear business attire (suit), not overalls.

## 2026-12-17 — `values-grid-meeting` not generated
The Values Grid sits only on Example Components; no page frame uses it (`components/values-grid.md`). Per the brief, image 17 is skipped unless the section comes back.

## Not made with AI
Team photos (real photos) and review/testimonial photos (a real person, or none). See the brief.

## 2026-12-17 — Third round and on the site (owner, done by Aniek)
16 case-sample-3 **v2** (business suit). Owner: "zet maar in de site", as **AVIF**. Total for the job: 60 images at 4K, **$18.00** (fal list price).

**AVIF: encode with `avifenc`, never with `sips`.** `sips … -s format avif` writes a tiled `grid` image with an `irot` box. Chromium (Chrome, Edge, the browser pane) reads its size but paints nothing: 15 of 16 images were blank on staging after the first upload. Re-encoded from the chosen files with libavif (`sips -Z <long side>` to PNG, then `avifenc -q 65 -s 6 -y 420`), tested by drawing each file to a canvas in Chromium, then uploaded again. Local copies: `generated/web/` (not in git). Sizes: hero cut-out 1007×1250 with alpha; photo-expert 1006×1500; stage slider 979×1460; split, CTA and careers 2000×1341; disciplines and cases 1200×805. 32–116 KB each.

**Assets in use** (alt text set on each asset; components with Image Alt "inherit" take it):

| Image | Asset |
|---|---|
| photo-hero-expert (v1 cut-out) | `6b2438b6ebbf3a73ad86da0e` |
| photo-expert (v1) | `6b24368e8a35a8101d17235a` (first upload; this one rendered) |
| stage-slider-photo (v1 on gradient) | `6b2438b8a4ed5645b254d820` |
| split-content-candidates (v1) | `6b2438b611cf6d91968d344e` |
| split-content-practitioners (v2) | `6b2438b7f474e83a71c23428` |
| split-content-how-it-works-recruiter (v2) | `6b2438b7697d217b02809431` |
| split-content-about-boardroom (v2) | `6b2438b6ebbf3a73ad86da1c` |
| split-controls-dashboard-meeting (v1) | `6b2438b84c1a71bf69b9c37e` |
| cta-split-colleagues (v1) | `6b2438b62453a666b89f17be` |
| careers-team (v2) | `6b2438b5c320cc5d315008d3` |
| discipline-cost-engineer (v1) | `6b2438b6d3064e3f62d2c98d` |
| discipline-project-controls-manager (v2) | `6b2438b630b1734de041cbbd` |
| discipline-reporting-dashboard (v2) | `6b2438b6ebbf3a73ad86da00` |
| case-sample-1 (v2) | `6b2438b6697d217b028093d3` |
| case-sample-2 (v1) | `6b2438b620f130c7ad153e45` |
| case-sample-3 (v2) | `6b2438b62453a666b89f17b0` |

**Where they are set**
- CMS Experts, Willem Jan: Photo = photo-expert, Hero Photo = hero cut-out. The item now shows a woman in the hero and a man on the card (both were the same man before); the name is a Figma placeholder, left as is.
- CMS Cases: the three items. CMS Team: Project Controls Manager, Cost Engineer, Reporting, and Project Director (uses case-sample-3).
- Split Content Image + Image Alt: Home (candidates, practitioners), Consulting Services (practitioners), Project Controls (dashboard-meeting, candidates), How It Works (recruiter), About (boardroom), Careers (careers-team).
- Visual Image in the stage slider on Project Delivery Experts (+ alt text, which described the old woman).
- CTA Split: the component **default** Image is the new CTA; no instance overrides it. About and How It Works had an overridden alt for the old photo; now the new alt.
- Card Expert Photo on Hire an Expert and Example Components (2×).

Staging crawl (25 pages): no old asset id left. **Old assets kept**: the 16 Getty-based ones and the 15 blank `sips` AVIFs (`6b24368…`, same file names as the good ones) are still in the asset panel, unused. Delete only with the owner's OK.

Still Getty, not part of this job: discipline Risk & Performance, Planning/Scheduling (photo-profile) and the team portraits.

## Fourth round: hero slider, disciplines, team, spotlight (2026-12-17)

Aniek Velthuizen, via Claude. Same rules as before: text-to-image only (Nano Banana Pro on fal.ai, scenes 18–29 in `generated/genereer.py`), AVIF via `avifenc -q 65 -s 6 -y 420`.

**Cleanup first (owner's OK).** The 31 unused assets were deleted (soft delete): the 16 Getty-based originals and the 15 blank `sips` AVIFs. Nine role/sector pages built after the earlier dump (Energy, Data Centres, Oil & Gas, Document Control, Planner/Scheduler, Project Controls Manager, Change Manager, Cost Controller, Project Director) still pointed at the old split images; their Split Content Image props now use `6b2438b84c1a71bf69b9c37e` (dashboard meeting) and `6b2438b611cf6d91968d344e` (candidates).

**Cut-out edge.** `uitknippen.swift` has a `strak` option: a steeper alpha ramp in the edge band, so a soft, slightly out-of-focus photo edge still gives a crisp silhouette. Use it for every hero/spotlight cut-out. Prompts for cut-outs now ask for deep focus (f/8) and for the shoulders and arms to stay inside the frame: an arm cut off by the frame edge leaves a hard vertical line once cut out (first scene 29).

**Hero slider: five experts, one person per item.** The hero shows the cut-out (`hero-photo`), the card shows a head-and-shoulders 4:5 crop of the same studio photo (`photo`, 600×750). Rule: never mix people between the two fields.

| CMS item | Hero | Card |
|---|---|---|
| Emery Dokidis (order 1) | photo-hero-expert `6b2438b6ebbf3a73ad86da0e` | card-expert-1 `6b2444b5cc1b3e875d8f770b` |
| Willem Jan Velthuizen (2) | photo-hero-expert-2 `6b2444b451b027a9de6349e2` | card-expert-2 `6b2444b5d6b4ca5e70482954` |
| Chance Dorwart (3) | photo-hero-expert-4 `6b2444b5a21e4a952b4683cf` | card-expert-4 `6b2444b560d8a5deba4f3f99` |
| Mei Lin Tan (4, new) | photo-hero-expert-3 `6b2444b55d070bf049e6cb8b` | card-expert-3 `6b2444b560d8a5deba4f3f7b` |
| Claire Hartman (5, new) | photo-hero-expert-5 `6b2444b5500e6d914830c334` | card-expert-5 `6b2444b52406840b8ae51adc` |

The two new names are placeholders like the existing ones (same bullets, quote and Google logo). Card Expert instances on Hire an Expert and Hire Project Delivery Experts use the matching card crops. Scene 19 was rewritten once because the first woman looked too much like the Getty spotlight woman.

**Other assets**

| Use | Asset |
|---|---|
| Discipline Planning / Scheduling (no planning board; meeting-table conversation, no laptop to avoid an Apple logo) | `6b2444b5a21e4a952b4683f2` |
| Discipline Risk & Performance | `6b2444b5ee71b13a21c033f2` |
| Team Floyd | `6b2444b55d070bf049e6ccd3` |
| Team Head of Delivery | `6b2444b56acd68434dda2ab9` |
| Team Lead Recruiter Controls | `6b2444b6c965b51c8037a568` |
| Team Head of Platform | `6b2444b6c4daa5f1162b8beb` |
| Spotlight reviews (man, cut-out), Spotlight Grid Image on Home, Clients, Hire an Expert, Hire Project Delivery Experts | `6b2444b6eacd1e14ae925cc0` |

**Team portraits are placeholders** until the team supplies real photos. Floyd is a named founder: replace his portrait with a real photo before go-live.

**Cost.** All rounds together: 94 images, $28.20 (`generated/log.csv`, gitignored).

**Spotlight expertise on Home** (scene 29 v1, cut-out, arms inside the frame): `6b2445dce535af71162054cc`. Also the Spotlight Grid component **default** Image now (was the Getty Lisette).

**All Getty-based assets deleted (owner's request, 2026-12-17)** so none can be used by accident: photo-chance, photo-emery, photo-expert, photo-profile, split-content-candidates, split-controls-dashboard-meeting, spotlight-expertise-lisette, testimonials-reviews-man, values-grid-meeting (was discipline Risk), and the four team portraits. Before deleting, every reference was moved:
- Component defaults: Spotlight Grid Image → `6b2445dce535af71162054cc`; Card Expert Photo → card-expert-2 `6b2444b5d6b4ca5e70482954`; Values Grid Image → dashboard meeting `6b2438b84c1a71bf69b9c37e`.
- Example Components, Card Profile: Project Controls Manager → `6b2438b630b1734de041cbbd`, Floyd → team-floyd, case card → case-sample-1 `6b2438b6697d217b028093d3`.

Staging crawl after publish (34 pages incl. Example Components and Styleguide): no old photo left. Kept on purpose: review avatars (real reviewers, not ours to replace), map, bars and score-ring graphics, webclips.
