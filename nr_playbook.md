# North Realty — playbook for every "edit this" (kit v8i, `nr_edit.py`)

Kit: `nr_edit.py` (v8i). Never post anything, add music, or invent a number or a claim.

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

## 4. Exact commands
Speed:
- always use `--keep-work` (the upright video, the clean audio, the transcript and the face track are re-used);
- preview only the changed parts at 540p;
- exactly ONE full 1080x1920 render per reel (fix in 540p previews first).

```bash
# preview only the parts to check, 540p (fast; nothing is final)
./venv/bin/python nr_edit.py CLIP.mp4 --graphics plan.json --out out --name NAME --keep-work --preview "0-6,12-20,end"
#   -> out/NAME_preview540.mp4, out/NAME_preview_frames/*.jpg (every 0.25 s), out/NAME_preview_report.json
#   NR_HDR_DEBUG=1 explains each header placement
# final 1080x1920 reel (~11 Mbps) + the final-render checklist. Exactly ONE full render per reel.
./venv/bin/python nr_edit.py CLIP.mp4 --graphics plan.json --out out --name NAME --keep-work --headers auto
```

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
  - end card.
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
| DeepFilterNet download blocked | the kit falls back to ffmpeg noise reduction (log line) – say so |
| no segmentation model | headers use a face-box estimate – check the header frames by eye |
| a scene, photo or fact is missing | never invent it – leave it out and say what is missing |
| clip will not upload / too big | ask for it in 1080p or shorter |
