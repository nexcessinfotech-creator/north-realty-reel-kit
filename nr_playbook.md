# North Realty — playbook for every "edit this" (kit v9c, `nr_edit.py`)

Kit: `nr_edit.py` (v9c: v9 "Explainer Director" + medium explainers that keep his body free, no empty boxes, depth, person effects, suburb map, cover; on top of v8i). Never post anything, add music, or invent a number or a claim.
v9 in one line: the graphics EXPLAIN. With the sound off, a viewer understands every point from the screen. You write a storyboard first (step 1b); the kit draws the explainers, places them by itself and checks them. `--no-explainers` gives the v8i reel for comparison.

**Sound design (on by default, `--no-sfx` turns it off):** the kit makes 5-10 short sounds itself (no downloads, no music):

| trigger | sound |
|---|---|
| hook (frame 0) | soft riser |
| word "click" | mouse click |
| word "call" | phone tap |
| "price / pricing / offers" | cash "ching" |
| tip 1/2/3 badge | ding |
| big word, spoken icon | pop |
| photo card / floor plan entering | whoosh |
| v9 explainer appears (its first word) | flow whoosh · compare ding · checklist click · dont low hit · stack pop · trend riser · tip ding · cta pop · map whoosh |
| v9b map pin drops / sticker pop | pop |

Each hits on its word, never two within 1 s, about 14 dB under his speech level, a further 8 dB ducked inside words, and at least 15 dB under the voice in every 20 ms window of a word. The log lists every sound (`[INFO] sound <kind> at <t> on <what>`); the checklist line "every spoken word present, and no sound effect covers a word" must PASS.
Umesh only writes "edit this": deliver the finished reel directly (no plan approval). Afterwards, change only what he asks for in plain words, then re-render.

## 0. Setup (once per chat)
- Clone the kit and check `nr_edit.py` (see INSTRUCTIONS_v8.md).
- Install the Python packages:
  ```bash
  python3 -m venv venv && ./venv/bin/pip install numpy opencv-python-headless pillow fonttools "av>=11,<16" faster-whisper mediapipe
  ```
- Next to the kit:
  ```bash
  git clone https://github.com/Vibha-Ramprakash/claude-video-effects && git -C claude-video-effects checkout 60840acc7e126a5e34068276a23e912ec4c8c34c
  ```
  This gives the face / body models (`models/yunet.onnx`, `models/selfie_segmenter.tflite`).
- The kit downloads Montserrat and the DeepFilterNet 0.5.6 CLI (pinned sha256) by itself.
- v9b: the kit's `assets/` folder holds `darwin_palmerston_z13.png` (OpenStreetMap, zoom 13) and `darwin_map.json` (61 suburbs with their pixel position) for the suburb map. Keep them next to `nr_edit.py`; map tiles are never downloaded.

## 1. Read the clip and pick its type
1. Quick pass (prints the transcript and the measured type, and caches the work):
   `./venv/bin/python nr_edit.py CLIP.mp4 --out out --keep-work --preview 0-0.2`
2. Read the transcript.
   - Several takes? Pick the cleanest one: complete, no stumble, ends on the call to action.
   - Any line to leave out? An address or an unclear sentence. Otherwise keep every word.
   - **Several clips**: put them in a sensible order by meaning (intro / hook, the points, call to action last) and keep every word of each.
   - **Talking clip plus a home tour or room clips**:
     - `nr_edit.py TALK.mp4 --detect-shots shots.json --footage TOUR.mp4` makes a draft shot list and a contact sheet.
     - Label each shot by hand from what is really in it.
     - Edit with `--footage TOUR.mp4 --shots shots.json`, so the real rooms show when he names them.
     - Real footage only: never AI or web images.
3. Type, as the kit measures it on the part that is used:

| type | how it looks | what the kit does |
|---|---|---|
| SELFIE | his face is ≥ 28 % of the height | gentle punch-ins (106–112 %) |
| TALKING_HEAD | studio, far from the camera | bigger punch-ins, text-behind-head hook |
| MIXED | he turns the camera to show the place | keeps ~2.5 s of each property view |
| WALKTHROUGH | moving camera, little talk | scene cuts |

Only force a type with `--type` if the measurement is clearly wrong.

## 1b. Director step (v9, every clip, BEFORE plan.json): `storyboard.md`
Read the transcript and write one row per IDEA he says: a claim, a reason, a tip, a warning, a comparison, a feature, a number, the call to action.

```
| time | his exact words | the idea in plain words | visual type | words on screen | position | why this helps a viewer |
|---|---|---|---|---|---|---|
| auto | well-presented properties are most likely to get offers earlier | A well-presented home gets offers sooner | flow | WELL-PRESENTED {sparkle} @well-presented ; OFFERS EARLIER {envelope} @offers | auto | the arrow shows WHY presentation matters |
```
- **time**: write `auto`; the kit fills in the output seconds in `<name>_storyboard.md` (and the log).
- **his exact words**: copied from the transcript; the explainer's parts are searched from here on.
- **visual type**: an explainer (`flow`, `compare`, `checklist`, `dont`, `stack`, `trend`) or a card made by the v8 parts (`hook`, `tip`, `header`, `photo`, `plan`, `end`).
- **words on screen**: the parts, separated by ` ; `. Each part: `TEXT {icon} @trigger words`, plus where useful `[good]` / `[bad]` (compare), `[items]` / `x3` (stack), `[down]` / `[up]` (trend), `[stamp]` (dont: the X stamp lands on that word), `<photo.jpg>` (photo inside a node, or a photo card row).
- **position**: `auto` (the kit decides, step 3b). **why**: one line on what a sound-off viewer gains.

Rules:
- Every idea gets ONE visual that shows its meaning, not just the word again.
- **Clean labels (v9b):** every on-screen text is 1-4 of his words from the same sentence, in his order, that read as a complete idea on their own. Drop fillers and articles (the, a, that, so, really, very); keep a negation with its verb. Good: "DISCOUNT", "MIGHT NOT SELL", "WORKING WITH BUYERS", "MORE INFORMATION", "OFFERS EARLIER". Bad: "THE DISCOUNT", "NOT SELL", "THE BUYERS". Never a word he did not say; digits only for numbers he said ("Third one" -> "3").
- **No gaps (v9b):** every sentence gets a visual that explains it (explainer, photo card, tip, big word, floor plan, map) - the intro line after the hook, context lines and the call to action too. From 1 s after the hook to the end card: never more than 4.5 s without an explainer / card / big visual (v9c). A long quiet stretch gets one more idea row from his words (e.g. TIPS 29-34 s: `BUYERS {buyer} [items] @the buyers`).
- **The call to action is ALWAYS shown** (type `cta`): phone icon + "GIVE US A CALL" (+ a down arrow with "LINK BELOW" if he says "link below"), or his exact CTA words ("LET US KNOW"). Selfie: the chest band at selfie sizes. Far framing: never on his body - above his head, or beside him as a tall narrow layout (disc above the words, one line at a time). Never skip it.
- **Tips** are `tip` explainers (text 64-80 px, ≤ 70 % wide). Until his point's first word only the number badge shows (no box); on that word the panel grows out of the badge with its words in one move (85 → 108 → 100 %): the big number on "first / second / third" + his words for the point (`1 [n1] @first thing ; PRESENTING YOUR PROPERTY @presenting your property`).
- 1 explainer per 3-6 s; it starts on the word that triggers it, every part on its own word (within 0.3 s), on screen 2.0-4.5 s.
- Something new on screen at least every 2.5 s across the whole reel (explainer / part, card, label, big word, icon, framing change).
- Never two of the same visual type in a row.
- If an explainer cannot fit at its medium size where he is, the kit tries tall narrow layouts beside him, a swap layout (one panel / line at a time) or no icons (a selfie also the chest band); if it still says NOT SHOWN, pick a simpler type or the next phrase.
- **No empty boxes (v9c):** a panel, board, slot or tick box never appears without its words or icon. Checklists / CTAs grow row by row; a swap shows the next line in the same frame the old one leaves; a depth board comes with the first words.

The kit turns the rows into plan items (`<name>_plan_v9.json`, merged with your `plan.json`) with `--storyboard storyboard.md`.

## 2. Write the graphics plan from his words only (`plan.json`)
- `"use"`: `{"from": <phrase only in that take>, "to": <its last words>}`.
  - Copy the words as printed in the transcript. `"#2"` means the 2nd time he says them. Seconds work too.
- `"drop"`: `[{"from": ..., "to": ...}]` for each sentence to leave out.
- `"fixes"`: only what the audio supports. Phrases work too: `{"from": "this decision", "to": "this dry season"}`. "Umesh" and "North Realty" are fixed automatically.
- `"keep"`: phrases that must stay in one caption.
- `"facts"`: words the brief gives that he doesn't say literally (tip names, "3 tips for sellers").
- `"hook"` (always; it is also the Instagram cover, visible from frame 0): a short phrase of his words or facts.
  - Talking head: drawn **behind his head** (e.g. `"3 TIPS FOR SELLERS"`).
  - Selfie: a big title (≥ 90 px, 1–2 lines, broken only between facts) in the clearest area for 2.2 s (e.g. `"3 BED · 2 BATH · 2 CAR"`). No zoom under it; the captions wait for it.
  - `"header"` with headers off uses the first topic's words.
- **One topic per subject**: `{"type":"header","start":"<first words of the topic>","headline":"3 BED · 2 BATH · 2 CAR","icon":"house"}`.
  - Write the **complete** fact; it is never shortened.
  - **Headers by judgement** (`--headers auto`, the default) are decided per topic:
    - ON only when a big (≥ 80 px) header fits fully **above** his head (far from the camera, clear space, e.g. studio tips);
    - OFF in selfie framing (face ≥ 28 % of the height), where it would shrink below 80 px or go behind his hair, and where photo cards / the floor plan carry the topic.
  - The log and the checklist say which topics got a header and why.
  - `--headers on` (v8h placement, 52–110 px, every topic) or `--headers off` when Umesh asks.
  - Numbers he said go in as digits.
- **Tips or list videos**: `{"type":"tip","start":"First thing","headline":"PRESENTATION"}` for each point. The orange 1 / 2 / 3 badge appears as he says "first / second / third".
- Icons: house, tag, people, pool, sun, map-pin, key, star, checklist, calendar, phone, bed, bath, car, kitchen, expand.
- **No photos?** Leave them out. Headers, tip badges, big words, spoken icons, karaoke captions, clean audio and the end card still come.

## 2b. The explainer types (v9 + v9b + v9c; drawn in code, MEDIUM size)
White rounded 20 px panels with a soft shadow, navy Montserrat Black words, big orange line-icons, a small orange accent under the words; green tick / red cross stamps. Every part pops in (85 → 108 → 100 % in about 8 frames) on its own word, breathes gently (1-2 %) while up, and fades out in 6 frames. No blur, no flash.

**Medium sizes (v9c, replaces the v9b hero rule):** big enough to read on a phone, never a giant box.
- Far (face < 15 % of the height): text 60-84 px (never under 56), icons 90-130 px, 35-60 % of the frame wide (a tall narrow layout beside him 28-45 %), at most 55 % of its free area (or the smallest layout that fits a small free area).
- Tip panels: text 64-80 px, at most 70 % wide.
- Selfie / close (face ≥ 15 %): text 52-68 px (never under 48), icons 70-100 px, 40-65 % wide.
- Map card: 60-70 % of the frame wide, never wider than 16:9.
- If the text would go under its minimum, the kit uses a swap or stacked layout, never a bigger box. The phone-view (360x640) check stays.
- trend: a chart panel (220 px far / 160 px selfie), self-drawing line + arrow head, gradient fill, a house riding the line, his words beside it. stack: items as big as the icons, dropping one per word. flow: nodes with icons + an arrow drawing node to node (swap: one node at a time). compare: two panels with a tick / cross stamp (swap: each panel with its own stamp). dont: the word, a red strike, a red X stamp. checklist: ticks that pop in, the panel grows row by row. JSON items (the storyboard writes these for you; you can also put them in `plan.json` directly):

| type | what it shows | JSON example |
|---|---|---|
| `flow` | cause → effect, 2-4 nodes; the arrow draws itself as he says the next part | `{"type":"flow","start":"well-presented properties","parts":[{"text":"WELL-PRESENTED","icon":"sparkle","at":"well-presented"},{"text":"OFFERS EARLIER","icon":"envelope","at":"offers"}]}` |
| `compare` | left vs right; at the end the good side gets a green tick and grows 105 %, the other a red cross | `{"type":"compare","start":"only one inspection","parts":[{"text":"ONE INSPECTION","icon":"eye","bad":true,"at":"one inspection"},{"text":"MORE INFORMATION","icon":"magnifier","good":true,"at":"more information"}]}` |
| `checklist` | 2-5 lines that tick on one by one | `{"type":"checklist","start":"they were shed and pool","parts":[{"text":"SHED","icon":"house","at":"shed"},{"text":"POOL","icon":"pool","at":"pool"}]}` |
| `dont` | the thing to avoid; a red cross draws over it, then a red X stamp; optional orange arrow to "do this instead" (only if he says it) | `{"type":"dont","start":"overpriced property","parts":[{"text":"OVERPRICED","icon":"tag","at":"overpriced"}]}` |
| `stack` | items drop in one after another on his words (count only what he said; no number = 3 items, no digits) | `{"type":"stack","start":"the buyers have many options","parts":[{"text":"MANY OPTIONS","icon":"house","items":true,"at":"many options"}]}` |
| `trend` | a real chart: a line going up / down (no axis numbers unless he said them) | `{"type":"trend","start":"require the discount","dir":"down","parts":[{"text":"DISCOUNT","at":"discount"},{"text":"MIGHT NOT SELL","at":"might not sell"}]}` |
| `tip` (v9b) | the TIP number badge on "first / second / third" + his words for the point | `{"type":"tip","start":"First thing","parts":[{"text":"1","n":1,"at":"first thing"},{"text":"PRESENTING YOUR PROPERTY","at":"presenting your property"}]}` |
| `cta` (v9b) | the call to action: phone disc + his CTA words, an arrow-down disc for "link below" | `{"type":"cta","start":"give us a call","parts":[{"text":"GIVE US A CALL","icon":"phone","at":"give us a call"},{"text":"LINK BELOW","icon":"arrow-down","at":"link below"}]}` |
| `map` (v9b/v9c) | a suburb he names (must be in `assets/darwin_map.json`): rounded map card 60-70 % wide and never wider than 16:9, the whole Darwin-Palmerston area, a 1.2 s eased zoom into the suburb, an orange pin drops with a bounce + ripple, the suburb name pill, "© OpenStreetMap contributors"; up 2.5-3.5 s. Selfie: in the chest band under his chin (never the face), the captions pause while it is up. Far: above his head; the card may tuck behind his hair (never his face); the pin, the pill and the credit sit only where nothing of him covers the card, clearly visible at 360x640 | `{"type":"map","start":"Zuccoli","parts":[{"text":"ZUCCOLI","suburb":"Zuccoli","at":"Zuccoli"}]}` |

- Photo cards stay. Their entry now changes each time (3D flip → slide → scale-pop), and the position alternates upper (above / beside his head) and lower where the upper one fits (it never fits in a selfie). A photo may sit inside a `compare` / `flow` node: `"image":"kitchen.jpg"` on the part.
- New icons: check, cross, heart, envelope, dollar, chart-up, chart-down, scale, magnifier, buyer, eye, sparkle, warning, link, arrow-down (`--gfx-sheet sheet.png` draws all 31).
- **Map (v9b):** the kit also adds a map by itself when he names a suburb that is in `darwin_map.json` (a common-word suburb such as Gray or Driver only after "in / at / of"). A suburb not in the file gets no map (a big word instead) - never guess a location. The map image and the suburb list live in the kit's `assets/` folder; map tiles are never downloaded at run time.
- Spoken icons and big words are left out while an explainer is up, and whenever their words are not his (e.g. "PRICE", "BUYING COST").
- The end card is the v8i one: blue "Umesh Patel" + headshot + orange "0404 748 528", "north realty", "Where every journey finds home." The screen-words check allows this fixed brand set (and the name tag and "© OpenStreetMap contributors").

## 3. Match photos and a floor plan to what he says
- Open every photo and name what it shows: front, kitchen, bedroom, lawn / block, pool…
- Photo card at the phrase where he names it:
  `{"type":"photo","start":"renovated kitchen","image":"image4.jpg","label":{"text":"RENOVATED KITCHEN","icon":"kitchen"}}`
  - A number label counts up ("700 m²").
  - Two photo cards in one topic become a carousel.
  - Each card stays ≥ 2.0 s.
  - If he is very close to the lens for that part, start the card where he turns the camera away. The big "away" card fills that moment.
- Floor plan: `{"type":"plan","start":..,"end":..,"image":"floorplan.jpg","highlight":{"label":"<his words>","box":[x0,y0,x1,y1]},"hide":[[x0,y0,x1,y1]]}`.
  - Boxes are pixels of the original image.
  - Always hide the printed address and the disclaimer. Check them on a crop.
- Photos from another listing are samples: labels use only his words, never their address.

## 3b. Auto layout (v9: where and how big, decided by the kit for every explainer)
- For every frame the explainer is up, the kit takes his face box + person mask (same framing as the render) and finds the free areas: above his head, left / right of his body, the lower area beside his legs. All of this stays inside the Instagram safe zones (top 8 %, bottom 15 %, right 12 % at 45-85 %), off the caption, the header, the hook / cover title, and nothing above 200 px.
- v9c: it picks the medium size that fits (rules in 2b; no widening to fill the area). Explainers may use the band between Instagram's top 8 % and 200 px, like the header. It never goes under the minimums: it reports "NOT SHOWN".
- **Hands and body free (v9c, far framing, face < 15 %):** an explainer never overlaps his person mask (body, arms, hands) - only a depth board edge / the map card may tuck behind his hair. Order: a) the band above his head (a tip already there steps back - the kit shows one explainer at a time); b) the free areas left / right of his body with tall narrow layouts (icon above the words, vertical flow, stacked compare); c) a swap layout in the band above his head. Never back onto his body. Selfie / close framing keeps the v9b order: free area, chest band (never his head), the band under his chin with the caption moved just below. Standing: beside him, on the side he is not facing. Selfie (face ≥ 28 %): in the band under his chin, and the caption moves just below it (one row if it fits, ≥ 60 px), still above the bottom 15 %.
- **Depth (v9b):** on 1-2 explainers per reel (far framing only, never selfie) a warm board behind the explainer tucks BEHIND his head (person mask in front, soft 2-3 px edge). Only the board goes behind him; every word, icon and tick stays in the free area (0 px under the mask). Where the mask flickers the board is dropped.
- If it only fits where a header is, the header steps back (4-frame fade) while the explainer is up and comes back after.
- The framing stays steady (no punch-in) under an explainer; the explainer follows him gently (≤ 70 px, selfie ≤ 30 px).
- Only one explainer or card on screen at a time: a photo card before an explainer ends earlier (never < 2.0 s on screen).
- `NR_EXP_DEBUG=<folder>` writes the free-area map of every explainer.

## 3c. Person effects, cover (v9b; real video only, never AI, never a changed face)
- **Sticker pop** (once per reel, on the hook; never in a selfie close-up): a clean white 9 px outline from his person mask + a soft shadow, a small 100 → 103 → 100 % pop, held 0.6 s, with a pop sound. Live video (no freeze-frame), so his lips stay in sync.
- **Name tag:** "Umesh Patel · North Realty" (blue / orange pill, slide + pop) for about 2.5 s from just after the hook (never on frame 0). It sits beside / below his shoulder, never on his face, a caption, an explainer or a card. In a selfie close-up, where his shoulders fill the bottom of the frame, it takes the clearest band.
- **Hand pointer:** an orange line from his hand to the explainer when he gestures toward it. It runs only if a mediapipe hand / pose landmark model is on disk (`hand_landmarker.task` / `pose_landmarker_lite.task` in the models folder); there are no downloads. The current install has none, so the kit skips it and says so in the checklist.
- **Cover:** `NAME_cover.jpg` (1080x1920) = the best frame of him (sharp, facing the camera, between words) + the hook big + a small "north realty" bar, with his face and the hook inside the centre 1080x1440 (Instagram's 3:4 grid crop).

## 4. Exact commands
Speed:
- always use `--keep-work` (the upright video, the clean audio, the transcript and the face track are re-used);
- preview only the changed parts at 540p;
- exactly ONE full 1080x1920 render per reel (fix in 540p previews first).

```bash
# plan only (fast): explainers placed, storyboard resolved, v9 checks on the plan -> out/NAME_preview_explainers.json
./venv/bin/python nr_edit.py CLIP.mp4 --graphics plan.json --storyboard storyboard.md --out out --name NAME --keep-work --preview 0-0.1
# preview only the parts to check, 540p (fast; nothing is final) - v9: the explainer windows from the json above
./venv/bin/python nr_edit.py CLIP.mp4 --graphics plan.json --storyboard storyboard.md --out out --name NAME --keep-work --preview "0-6,12-20,end"
#   -> out/NAME_preview540.mp4, out/NAME_preview_frames/*.jpg (every 0.25 s), out/NAME_preview_report.json
#   NR_HDR_DEBUG=1 explains each header placement
# final 1080x1920 reel (~11 Mbps) + the final-render checklist. Exactly ONE full render per reel.
./venv/bin/python nr_edit.py CLIP.mp4 --graphics plan.json --storyboard storyboard.md --out out --name NAME --keep-work --headers auto
# v8i behaviour for comparison (no director step, no explainers, no auto layout)
./venv/bin/python nr_edit.py CLIP.mp4 --graphics plan.json --out out --name NAME_v8i --keep-work --no-explainers
```

**Self-review before the full render (v9 / v9b / v9c):** look at every explainer frame of the 540p preview, also shrunk to a phone-size 360x640 view, and answer for each: "Is the explainer the first thing the eye goes to after his face?", "Is every word readable?", "With the sound off, does a viewer understand this point?" and "Is it on his face, cut off, too small or cluttered?". Fix every NO in the storyboard / plan, re-preview, then render once. The plan-only run already prints every v9 / v9b checklist line except the frame-level ones.

## 5. Checks before delivering
- The log ends with **ALL CHECKS PASSED**.
- `NAME_checklist.json` is PASS on every line:
  - hook on frame 0;
  - headers;
  - sharp face;
  - no flash;
  - nothing on his face;
  - safe zones;
  - cards 75–80 % wide and ≥ 2.0 s;
  - captions;
  - words;
  - audio / LUFS;
  - background;
  - end card;
  - v9 (with explainers):
    - every storyboard idea has an explainer or a card (skipped ones listed with why), never two of the same type in a row;
    - explainer text ≥ 48 px, every explainer inside the safe zones;
    - 0 px overlap between any explainer and his face / head mask, the caption, the header or the hook (every frame, and re-detected on the final render);
    - each explainer part within 0.3 s of its word, each explainer 2.0-4.5 s;
    - longest stretch with nothing new on screen ≤ 2.5 s (whole reel);
    - no on-screen word he did not say (except the brand set: North Realty, Umesh Patel, 0404 748 528, Where every journey finds home, © OpenStreetMap contributors);
  - v9b:
    - explainer size (v9c medium ranges): each explainer's width %, text / icon px and share of its free area, FAIL if bigger or smaller than its range;
    - labels read as a complete idea (every label listed; FAIL on a fragment, a leading article or a word he didn't say);
    - longest stretch without an explainer / card / big visual ≤ 4.5 s (v9c), every sentence explained, the call to action shown;
    - depth (which explainers; FAIL if any text is under his mask or the mask edge flickers);
    - person effects (sticker / pointer / name tag and where; FAIL if one hits his face or covers a caption; lip sync kept);
    - cover (face sharp, hook readable at 360 px wide, both inside the 3:4 crop).
  - v9c:
    - no empty boxes: FAIL if any frame shows a panel / board / box with no text or icon;
    - hands and body free: 0 px overlap with his person mask for every far-framing explainer (live mask every frame, re-detected on the final render); the map pin / name / credit never behind him.
    - `render_time` (wall clock of the one full render, < 600 s) and `log_lines` (every check line of the log; FAIL names the failing line) - the checklist can no longer say all PASS while the log has a FAIL.
- Run full renders one at a time: two at once slow each other down past the 10-minute limit.
- `NAME_storyboard.md` = the storyboard with output times, the place the layout chose and what the kit did.
- `[INFO] ... footage` lines are things the original clip makes impossible (his head filling the top of the frame, phone motion blur). Name them when you deliver.
- Look at the contact sheets `NAME_check_NN.jpg` (one frame every 0.5 s) yourself:
  - spelling: "North Realty", "Umesh", suburbs;
  - no address from sample photos;
  - nothing on his face.

## 6. When something is missing or fails

| problem | what to do |
|---|---|
| `plan "use": ... not found` | copy the phrase exactly from the transcript, add `#n`, or use seconds |
| a header "steps out" for a moment | his head fills the top of the frame there (footage) – OK, say so |
| card "no room under his face" / missing | start it where he turns the camera away, or at another phrase; never fake it |
| a `[FAIL]` line | fix the plan or the rule, re-check with `--preview`, then do the second (last) full render |
| `NOT SHOWN <explainer>: no free area ... at 48 px` | simpler type (fewer / shorter boxes from his words), another phrase, or let a card carry the idea; note it in the storyboard |
| `NOT SHOWN ... before ... can be up 2.0 s` / `photo card` | the ideas are too close: merge them or move one to a later phrase |
| "longest stretch with nothing new" FAIL | add an idea row there, start a card on an earlier phrase of the same sentence, or give the label its own word |
| "longest stretch without an explainer" / a sentence NOT EXPLAINED | add a row for that sentence (tip, cta, stack, a photo card...) |
| a label "fragment" / "leading article" | use a complete idea from his words: "MIGHT NOT SELL" not "NOT SELL", "DISCOUNT" not "THE DISCOUNT" |
| DeepFilterNet download blocked | the kit falls back to ffmpeg noise reduction (log line) – say so |
| no segmentation model | headers use a face-box estimate – check the header frames by eye |
| a scene, photo or fact is missing | never invent it – leave it out and say what is missing |
| clip will not upload / too big | ask for it in 1080p or shorter |
