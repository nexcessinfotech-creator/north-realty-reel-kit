#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
North Realty Edit Kit  -  nr_edit.py  v9c (v9 "EXPLAINER DIRECTOR" + medium explainers, depth, person effects, map, cover)
v9c: NO EMPTY BOXES (a panel / board only with its words; tip panels grow out of their badge), HANDS AND BODY FREE
  (far framing: 0 px on his body / arms / hands - above his head, beside him (tall narrow layouts) or swap), MAP
  CARD 60-70 %% wide, never wider than 16:9 (selfie: chest band, captions pause; far: tucks behind his hair), <= 4.5 s
  without an explainer, MEDIUM sizes (far 60-84 px, icons 90-130, 35-60 %% wide, <= 55 %% of its free area; tip
  64-80 px, <= 70 %%; selfie 52-68 px, icons 70-100, 40-65 %%).
v9b: HERO explainers that fill their free area (far: text 72-120 px, icons 140-220 px, >= 60 %% wide; selfie / close:
  60-84 px, icons 100-140 px in the chest band), richer visuals (real trend chart, big stack / flow / compare / dont,
  ticks that pop), clean labels (1-4 of his words, a complete idea), no gaps (<= 6 s without a visual, every sentence
  explained, the call to action always shown: types tip / cta), the v8i end card, DEPTH (1-2 explainer boards tuck
  behind his head), STICKER POP, NAME TAG, HAND POINTER (only with a hand model on disk), animated SUBURB MAP
  (assets/darwin_palmerston_z13.png + darwin_map.json, (c) OpenStreetMap contributors), NAME_cover.jpg.
v9: the graphics EXPLAIN what he says - a viewer with the sound off understands each point from the screen.
  A DIRECTOR STEP: --storyboard storyboard.md = one row per idea he says (time | his exact words | the idea in
    plain words | visual type | words on screen | position | why this helps a viewer). The kit turns the rows into
    plan.json items (<name>_plan_v9.json), writes the resolved storyboard (<name>_storyboard.md, also in the log).
  B SIX EXPLAINER TYPES drawn in code (white rounded 20 px panels, soft shadow, Montserrat, North Realty colours):
    flow (cause -> effect, arrows draw themselves), compare (left vs right, green tick / red cross, good side 105 %),
    checklist (lines tick on one by one), dont (red cross draws over it + X stamp, optional arrow to "do this"),
    stack (items drop in), trend (a line going up / down, no axis numbers). Every part on its own word; 2.0-4.5 s;
    each type its own short sound. Photo cards vary their entry (3D flip / slide / scale-pop) and position.
    New line-icons: check, cross, heart, envelope, dollar, chart-up, chart-down, scale, magnifier, buyer, eye,
    sparkle, warning, link.
  C AUTO LAYOUT per explainer from his person mask + face box in every frame it is up (and the follow offset):
    the biggest size that fits (text >= 48 px, <= 80 % wide) in the best free area for the framing, inside the
    Instagram safe zones, 0 px on his head, the caption, a header or the hook; it follows him gently.
  D --no-explainers = v8i behaviour (for comparison).
v8g (v8 "GRAPHICS PLAN" line)
v8g (on top of v8f - every earlier feature kept; every rule is worked out from each clip's own face / framing / timing):
  1 HEADERS ON ONE LINE: every header is one line, its size fitted to the width (60-110 px). A segmentation pre-pass
    measures the top of his head in every frame; the kit then picks the biggest one-line header that is (a) fully
    above his head, (b) behind his head with at most 10 % of the letters hidden and every word readable, (c) the
    same, moved to the left / right top corner, or (d) under his chin; if none works for the whole topic it is
    split at the cuts and tried again. Readability is measured again at render time on the real person mask.
    Tip items get an orange number badge (TIP 1 / 2 / 3) in front of the header line.
  2 BIG CARDS: photo cards are 75-80 % of the frame width (the photo is cropped to the card's shape if needed),
    their bottom edge on / above the 85 % line, 4 % clear of his face, a little left of centre (out of Instagram's
    right 12 %). While a card is up the caption sits ON the card's top edge as a navy title tab; the label pill and
    the count-up sit in the card's bottom-left corner. Zoom-ins are switched off under a card.
  3 END CARD: the name / phone bar ends before the right 12 %; the whole block (logo, tagline, bar, headshot) sits
    below his face and above the bottom 15 % (scaled down if it does not fit).
  4 GENERAL: plan "use" / "drop" pick the take and leave out sentences ({"from": phrase|seconds, "to": ...});
    with a plan, spoken icons and big words still appear wherever no card / header says the same thing (so a clip
    without photos keeps the full look); a text hook (behind his head) and headers never overlap; work cache
    (--keep-work re-uses the upright video, clean audio, transcript and face track); --preview A-B,C-D renders only
    those output seconds at 540p; after the final render the kit re-checks the rendered frames (every 0.5 s, every
    card frame, every header change) and re-transcribes the reel to confirm every kept word is there.
v8 "GRAPHICS PLAN" (on top of v7 "NEXT LEVEL"  (kinetic hook, transitions, impact, kinetic captions,
cinematic look, whole-room B-roll, popping bubble, pace)
Turns any raw clip from Umesh Patel (North Realty NT) into a finished 1080x1920 Instagram reel.
No questions asked: it measures the clip, decides the style, edits, checks itself and renders.

v8d: photo cards FLOAT over the real full-screen video (rounded, orange border, shadow + orange glow, slight 3D
  tilt, push-in; rise from his chest over 10 f with a low whoosh, slide down over 8 f), never on his face (4 % gap)
  or the header, >= 80 % wide in the photo's real shape; big (90 %) over the real footage while his face is away
  or at the frame edge. Header on a soft navy backing, kept off his hair. Captions centred ~76 %, above IG's
  bottom 15 %, next to a card. End card block in the lower third. ~11 Mbps. NR_ONLY=t1,t2 env = preview frames.
v8c: no full-screen photo cards (always the split frame - real footage below, last good crop held when he turns
  away); the header stays on during cards inside the navy panel (card moved down); bigger header (kicker >= 40 px
  bold + soft shadow, headline >= 72 px); never cut the top of his head (>= 3 % above his hair) - when his head sits
  too high his frame moves down under a navy header band (translation only, bottom cropped, nothing blurred);
  caption boxes grow with the words shown (no empty box / empty second line); end card over the real last frame,
  darkened with a soft gradient, not blurred.
v8b (fixes after review): the real background stays exactly as filmed - no blur, no darkened copy, no cut-out of
  him; the frame is never moved to leave a gap. Header on top of the real video with only a soft dark gradient at
  the very top; punch-ins zoom from the top edge so his face moves down, and a header is drawn smaller when his face
  still sits high. Photo cards SPLIT the frame: card at 6 % on a Navy panel, his normal video below cropped around
  his face (5-frame slide, the edge never crosses his face); where his face is not fully in the filmed shot the
  card goes full (no half face ever). Floor plan: full screen, opaque, cut in / out. Captions: always under his chin
  (in the Navy strip under a card), no hyphens, never 1-2 words left alone. Background pop is off with a plan.
v8 "GRAPHICS PLAN" - everything from v7, plus (only with --graphics plan.json; without it the kit is exactly v7):
  1 TOPIC HEADER near the top, never over his face: a line-icon between two thin orange hairlines, a letter-spaced
    orange kicker (~30 px, Montserrat SemiBold), a white Montserrat Bold headline (~64 px, soft shadow). It changes
    at each new topic: the old one fades up and out (7 f), the new one rises in (9 f, lines 1 f apart). If his head
    is too high (selfie), his frame moves down and the gap shows a blurred, darkened copy of the frame.
  2 NUMBERED TIPS: type "tip" -> kicker "TIP 1 OF 3", headline = the point; the number pops in an orange circle.
  3 PHOTO CARDS: a given photo of what he is talking about, in a rounded card (r 28, thin orange border, soft
    shadow, slight 3D tilt) under the header; rises in from his chest (scale + blur, 10 f), Ken Burns inside, goes
    back out the same way. While a card is up his video shrinks into the lower part, so the card never covers his face.
  4 FLOOR PLAN REVEAL: the plan (cropped to the drawing - borders, address and disclaimer fall away; "hide" boxes
    are whited out) grows to full width on navy with a soft glow; then the named room gets an orange outline and a
    soft orange fill.
  5 THE PLAN: --graphics plan.json = items {start, end, type: header|tip|photo|plan, kicker, headline, icon, image,
    highlight {label, box [x0,y0,x1,y1] in image px}, focus [fx,fy], hide [[...]]}; start / end are seconds of the
    input clip or a phrase he says ("front area", "kitchen#2"). Optional top-level: "hook" (text from his words,
    or "header" = the first header is the hook / cover), "fixes" [{from, to}] (caption words the audio supports),
    "facts" (words the user gave). Every word is checked against the transcript + facts. With a plan, the v3-v7
    spoken icons and big words are replaced by the plan (both still work without --graphics).
  6 LINE-ICONS drawn in code: house, tag, people, pool, sun, map-pin, key, star, checklist, calendar, phone, bed,
    bath, car, kitchen, expand.   python nr_edit.py --gfx-sheet sheet.png  -> every icon + a header + a tip.

v7 "NEXT LEVEL" - everything from v6, plus (each can be switched off):
  1 KINETIC HOOK  (0-1.5 s): starts 115 % zoomed, eases to 100 % in 10 frames with zoom motion blur (frame 0 stays
    clean = cover, no flash); hook words pop in one by one (60->105->100 %, slight blur, 3 frames apart), still
    behind his head. A clean cover image (<name>_cover.jpg, full title) is written too.   --no-kinetic-hook
  2 TRANSITIONS on about every 2nd-3rd cut and on every B-roll in/out: zoom-blur (6 f), whip-pan with horizontal
    motion blur (6 f), light-leak sweep (8 f); never two of the same in a row; each with a whoosh. --no-transitions
  3 IMPACT on the big word and the key line: camera shake (max 6 px, decays over 8 frames) + soft low hit.
                                                                                                    --no-impact
  4 KINETIC CAPTIONS: every word pops in (90->108->100 %); the active word is Orange at 108 %. --no-kinetic-captions
  5 CINEMATIC LOOK: S-curve, warm skin, cooler shadows, highlight roll-off, 1.5 % fine grain, 15 % vignette;
    B-roll colour-matched to the talking shots before the grade.                               --no-cinematic
  6 WHOLE-ROOM B-ROLL: a 16:9 shot is never cut to a tight 9:16 middle - wide rooms PAN across the full width over
    the shot (direction = camera motion), details slowly zoom in. Every shot is scored (sharpness, exposure / blown
    windows, clean composition) and the best per label is used. Labels: laundry is not bathroom; a shed is
    "garage/shed", not gym. Offline super-resolution if a model is on disk, else lanczos + halo-free sharpen.
                                                                                                --no-whole-room
  7 BUBBLE bottom-left, >= 60 px above the captions, visible soft shadow, pops in 0->110->100 % over 8 frames.
                                                                                                --no-bubble-pop
  8 PACE: something changes every 1.5-2.5 s (cut, transition, visual, B-roll, punch) - never added during the
    call-to-action line or the end card.                                                            --no-pace

v6: --footage tour.mp4 --shots shots.json = a SHOT LIBRARY of the real property (scene-detected shots, each labelled
    by a person: drone, front, street, living, kitchen, dining, bedroom, bathroom, laundry, pool, outdoor, garage,
    gym, hallway; shots with burned-in text / a logo are marked "use": false). When he SAYS a room ("kitchen",
    "pool", "yard" -> outdoor ...) that shot fills the 9:16 frame (centred crop, slow push-in, light sharpen);
    "home / house / property" -> drone or front, "presenting / well-presented" -> best-looking living or kitchen,
    "buyers / inspection" -> front. Never a shot of a different room, never AI or stock footage.
    Umesh stays on screen as a round cut-out BUBBLE (segmentation, white 6 px ring, soft shadow, 32 % of the width)
    bottom-left above the captions; captions keep running. Each B-roll 1.5-3 s, at most one every 3 s, never in the
    hook, the key line, the call to action or the end card. An icon that would meet a B-roll moves to the next time
    the same idea is said, or is dropped. A WALKTHROUGH clip keeps the v5 behaviour (footage ignored).
    python nr_edit.py --detect-shots shots.json --footage tour.mp4  -> draft shot list (+ contact sheet) to label
    python nr_edit.py --shot-sheet sheet.jpg --shots shots.json       -> contact sheet of the labelled library
    Everything else exactly as v5.
v5: label comes in WITH the icon and is fully readable <= 0.2 s after the word (draw-on 8 frames, all strokes
    at once, solid fills); single-word labels Orange; the reframing at the end of the hook eases over 9 frames
    (the visual glides with him); arrow keeps its shape in its loop. Everything else as v4.
v4: every spoken visual STARTS on its word (+-0.2 s; holds shortened to >= 1.2 s or cross-faded, never delayed);
    no icon + big word for the same idea; the hook title is fully visible from frame 0 (cover); visuals fit the
    real space beside / above his head (>= 45 % width, no moving him down, no blurred band); labels bigger
    (cap height >= 45 % of the icon); big words get a Navy outline; complete end card held >= 2 s.
v3: spoken visuals are HERO graphics (icon 300-360 px, label 80-90 px, 55-75 % of the width) with draw-on +
    pop IN, icon-specific hold loops, 90 %-fade OUT, whoosh + pop; one for every matched concept (>= 1.8 s apart);
    the hook title sits higher so (almost) every letter stays readable. Everything else as v2.
v2 adds (each can be switched off):
  big pop-in captions (Montserrat Black)           --no-big-captions
  hook title BEHIND Umesh's head (segmentation)    --no-text-behind
  background pop (blur + darken behind Umesh)      --no-bg-pop
  1-2 big keyword words with zoom-punch            --no-big-words
  push-in inside every shot + zoom-punches         --no-motion
  self-made whoosh / pop sound effects             --no-sfx
  spoken visuals: 53 code-drawn HERO icons         --no-visuals
  real property photos when he names the room      --photos photos.json
  animated end card                                --no-end-anim
  orange progress bar                              --no-progress
fixes: drops false starts / repeated takes / an unfinished last sentence; renders a 30 s clip in a few minutes.

usage:
    python nr_edit.py raw.mp4                 -> raw_NR_edit_v7.mp4 next to the input  (--name NAME to rename)
    python nr_edit.py raw.mp4 --footage tour.mp4 --shots shots.json   -> with B-roll of the real home
    python nr_edit.py raw.mp4 --out DIR       -> output folder
    python nr_edit.py raw.mp4 --checks        -> also writes 6 check frames + a contact sheet
    python nr_edit.py raw.mp4 --graphics plan.json  -> v8 topic headers / tips / photo cards / floor plan
    python nr_edit.py --icon-sheet icons.png  -> draws every icon of the library with its name
    options: --whisper small.en  --type TALKING_HEAD|SELFIE|WALKTHROUGH|MIXED  --keep-work
    photos.json: [{"file": "kitchen.jpg", "label": "kitchen"}, ...]   (labels: bedroom, bathroom, kitchen,
                 living, garden, pool, garage, front, ...; a photo is shown only when he says that word)

needs: ffmpeg + ffprobe, Python 3.10+, numpy, opencv-python, pillow, fonttools, faster-whisper
       (faster-whisper needs PyAV: pip install "av>=11,<16"), mediapipe (selfie segmentation; model file
       models/selfie_segmenter.tflite from the claude-video-effects folder - runs offline)
"""
import argparse, difflib, glob, hashlib, json, math, os, re, shutil, subprocess, sys, time, urllib.request, wave
from fractions import Fraction

import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VERSION = 'v9c'

# ------------------------------------------------------------------ brand + rules
W, H = 1080, 1920
ORANGE, NAVY, BLUE = (0xF3, 0x98, 0x40), (0x25, 0x40, 0x53), (0x1B, 0x7A, 0xAA)
WARM, WHITE, BLACK = (0xF0, 0xE8, 0xE0), (255, 255, 255), (0, 0, 0)
NAME, PHONE, BRAND, TAGLINE = "Umesh Patel", "0404 748 528", "north realty", "Where every journey finds home."

PAD, MIN_PAUSE, AFADE = 0.08, 0.25, 0.010          # pause cutting
PAD_IN = 0.12                                       # v8g: a little more before a word (soft onsets: th, f, h)
WORD_PAUSES = True                                  # v8f: cut every gap between words > MIN_PAUSE
CAP_X0, CAP_X1 = 0.06 * W, 0.82 * W                 # caption safe x range (IG buttons on the right)
CAP_CX = (CAP_X0 + CAP_X1) / 2
CAP_MAXW = min(0.80 * W, CAP_X1 - CAP_X0)
CAP_MIN_Y, CAP_MAX_Y = 0.76 * H - 60, 0.85 * H      # v8d: caption centre ~74-78 %, bottom above IG's bottom 15 %
CAP_CY0, CAP_CY1 = 0.76 * H, 0.80 * H               # v8g: caption centre between 76 % and 80 % of the height
TOP_SAFE = 200                                      # only the progress bar may live above this line
TOPMIN = 236                                        # top of hook / visuals (shadows stay below 200 px)
TOP0, TOP1 = TOPMIN, 0.19 * H                       # fallback hook box band
HOOK_T0, HOOK_T1 = 0.0, 3.0                         # hook on frame 0 = Instagram cover
HOOK_EASE = 9                                       # frames: reframing glide when the hook ends
DRAW_F, LABEL_F = 8, 5                              # icon draw-on frames, label fully in after LABEL_F frames
END_DUR, END_FADE = 2.9, 0.3                        # animation 0.8 s + complete card 2.1 s
MAX_SHIFT = 0.30 * H                                # max headroom shift for top elements (hero visuals)
HEAD_GAP = 30                                       # visuals keep this many px above the top of the head
LEVELS = {  # wide, tight, first 1.5s, key line
    'TALKING_HEAD': dict(WIDE=1.00, TIGHT=1.12, FIRST=1.18, KEY=1.28),
    'MIXED':        dict(WIDE=1.00, TIGHT=1.12, FIRST=1.18, KEY=1.28),
    'SELFIE':       dict(WIDE=1.00, TIGHT=1.06, FIRST=1.08, KEY=1.12),
    'WALKTHROUGH':  dict(WIDE=1.00, TIGHT=1.00, FIRST=1.00, KEY=1.00),
}
CAP_EM_V1, CAP_EM = 72, 94          # caption font size (px em): v1 ~72 (cap height ~50), v2 +30% (cap height ~66)
HB_MIN, HB_MAX = 118, 160           # text-behind-head em range
BIG_MIN, BIG_MAX = 150, 220         # big keyword em range
PUSH, PUNCH = 0.04, 0.08            # push-in inside every shot, zoom-punch on key words / visuals
SFX_UNDER = 14.0                    # v8i: dB under his speech (RMS); during words >= 15 dB under, per 20 ms
# v7 NEXT LEVEL
KH_F, KH_ZOOM, KH_STEP, KH_WORD_F = 10, 0.15, 3, 5   # kinetic hook: 115->100 % in 10 f; words 3 f apart, 5 f pop
TR_FRAMES = {'xfade': 4}                            # v8h: only soft 4-frame crossfades (B-roll in / out)
TR_ORDER = ['xfade']                                # zoom / whip blur and the light-leak flash are gone
SHAKE_PX, SHAKE_F = 6.0, 8                           # impact camera shake
GRAIN = 0.015                                        # 1.5 % fine film grain
KC_GAP = 0.10                                        # kinetic captions: extra word gap (em) for the 108 % word
PACE_MAX = 2.5                                       # something changes at least every 2.5 s
BUB_GAP_CAP, BUB_POP_F = 60, 8                       # bubble >= 60 px above captions, pop 0->110->100 % in 8 f

BRAND_PROMPT = "Umesh Patel from North Realty NT, Darwin and Palmerston real estate."
SUBURBS = ['Darwin', 'Palmerston', 'Zuccoli', 'Fannie Bay', 'Woodroffe', 'Rosebery', 'Bakewell', 'Muirhead',
           'Nightcliff', 'Rapid Creek', 'Parap', 'Stuart Park', 'Larrakeyah', 'Casuarina', 'Leanyer', 'Karama',
           'Malak', 'Marrara', 'Coconut Grove', 'Millner', 'Jingili', 'Wanguri', 'Wagaman', 'Wulagi', 'Anula',
           'Nakara', 'Brinkin', 'Alawa', 'Moil', 'Tiwi', 'Lyons', 'Durack', 'Moulden', 'Bellamack', 'Farrar',
           'Mitchell', 'Johnston', 'Gunn', 'Driver', 'Gray', 'Yarrawonga', 'Berrimah', 'Howard Springs',
           'Humpty Doo', 'Coolalinga', 'Virginia', 'Bees Creek', 'Girraween', 'Holtze', 'Lee Point', 'Cullen Bay',
           'Bayview', 'Woolner', 'Ludmilla', 'The Narrows', 'Winnellie', 'Pinelands', 'Knuckey Lagoon',
           'Northcrest', 'Berry Springs', 'Noonamah', 'Batchelor', 'Litchfield', 'Larrimah', 'The Gardens']
COMMON_SUBURB_WORDS = {'driver', 'gray', 'gunn', 'mitchell', 'johnston', 'virginia', 'lyons', 'moil', 'the gardens',
                       'the narrows'}
UMESH = {'umesh', 'pumesh', 'bumesh', 'omesh', 'humesh', 'yoomesh', 'umash', 'umesch', 'oomesh', 'umeesh', 'ummesh', 'umish', 'yumesh', 'youmesh', 'umes', 'umeshh'}
JARGON = [  # (phrase, pill label) - label is a category, never a fact
    ('stamp duty', 'BUYING COST'), ('lenders mortgage insurance', 'LOAN COST'), ('lmi', 'LOAN COST'),
    ('settlement', 'FINAL STEP'), ('appraisal', 'PRICE CHECK'), ('auction', 'SALE METHOD'),
    ('offers over', 'PRICE GUIDE'), ('deposit', 'DEPOSIT'), ('first home buyers', 'FIRST HOME'),
    ('first home buyer', 'FIRST HOME'), ('pre-approval', 'FINANCE'), ('preapproval', 'FINANCE'),
    ('interest rates', 'RATE'), ('interest rate', 'RATE'), ('rental yield', 'INVESTORS'), ('equity', 'FINANCE'),
    ('capital growth', 'GROWTH'), ('valuation', 'BANK VALUE'), ('conveyancer', 'LEGAL'), ('cooling off', 'CONTRACT'),
    ('body corporate', 'UNITS'), ('strata', 'UNITS'), ('open home', 'VIEWING'), ('just sold', 'SOLD'),
    ('sold', 'SOLD'), ('just listed', 'LISTED'), ('under contract', 'UNDER CONTRACT'), ('price guide', 'PRICE GUIDE'),
    ('expressions of interest', 'SALE METHOD'), ('dry season', 'TIMING'), ('wet season', 'TIMING'),
    ('well-presented', 'SELLER TIP'), ('well presented', 'SELLER TIP'), ('presentation', 'SELLER TIP'),
    ('styling', 'SELLER TIP'), ('offers', 'BUYERS'), ('mortgage', 'FINANCE')]
NUMW = dict(zero=0, one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10, eleven=11,
            twelve=12, thirteen=13, fourteen=14, fifteen=15, sixteen=16, seventeen=17, eighteen=18, nineteen=19,
            twenty=20, thirty=30, forty=40, fifty=50, sixty=60, seventy=70, eighty=80, ninety=90)
SCALEW = {'hundred': 100, 'thousand': 1000, 'k': 1000, 'grand': 1000, 'million': 10 ** 6, 'mil': 10 ** 6}
UNITS = {'bedroom', 'bedrooms', 'bed', 'beds', 'bathroom', 'bathrooms', 'bath', 'baths', 'car', 'cars', 'year',
         'years', 'week', 'weeks', 'day', 'days', 'month', 'months', 'sqm', 'square', 'metres', 'meters', 'acres',
         'acre', 'homes', 'houses', 'properties', 'offers', 'buyers', 'minutes', 'hectares', 'percent'}
CTA_RE = re.compile(r"\b(call|ring|dm|message|contact|reach out|book|get in touch|follow|click|link|text me|"
                    r"let me know|let us know|comment|free appraisal|appraisal)\b", re.I)
FILLERS = {'so', 'hi', 'hey', 'hello', 'guys', 'everyone', 'okay', 'ok', 'well', 'um', 'uh', 'alright', 'right',
           'yeah', 'and', 'now', 'look'}
STOPS = {'the', 'a', 'an', 'to', 'of', 'and', 'or', 'for', 'at', 'in', 'on', 'with', 'is', 'are', 'you', 'your',
         'this', 'that', 'be', 'it', 'by', 'from', 'my', 'our', 'should', 'these', 'those'}
LEAD_INS = ['are you thinking of', 'are you thinking about', 'thinking of', 'thinking about', 'are you', 'do you want to',
            'do you', 'did you know', 'want to', 'i want to talk about', 'today', 'so', 'hey guys', 'hi guys']
DANGLING = {'and', 'but', 'or', 'so', 'because', 'the', 'a', 'an', 'to', 'of', 'with', 'if', 'that', 'which', 'for',
            'your', 'my', 'is', 'are', 'was', 'were', 'in', 'on', 'at', 'then', 'like', 'um', 'uh', 'as', 'when'}
REPEAT_OK = {'very', 'really', 'no', 'so', 'bye', 'yeah', 'yes', 'go', 'big', 'ha'}
BIG_TERMS = {'offers': 2, 'offer': 2, 'sold': 1, 'buyers': 3, 'profit': 2, 'record': 2, 'demand': 2, 'free': 2,
             'growth': 2, 'premium': 3, 'value': 3, 'price': 3, 'now': 5, 'first': 5}


def log(*a):
    print(*a, flush=True)


def run(cmd, cwd=None):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=cwd)
    if r.returncode:
        raise RuntimeError("command failed: %s\n%s" % (' '.join(map(str, cmd[:8])), r.stderr[-3000:]))
    return r.stdout, r.stderr


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def rect_hit(a, b, margin=0):
    """a,b = (x0,y0,x1,y1); True if they overlap (with margin around b)."""
    return not (a[2] <= b[0] - margin or a[0] >= b[2] + margin or a[3] <= b[1] - margin or a[1] >= b[3] + margin)


def ease_out(u):
    u = clamp(u, 0.0, 1.0)
    return 1 - (1 - u) ** 3


def ease_io(u):
    u = clamp(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ fonts
FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"


def _fetch(url, dest):
    data = None
    try:
        data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'nr-edit'}), timeout=30).read()
    except Exception:
        try:
            data = subprocess.run(['curl', '-sSLf', '--max-time', '60', url], stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, check=True).stdout
        except Exception:
            data = None
    if not data or data[:4] not in (b'\x00\x01\x00\x00', b'true', b'OTTO') or len(data) < 50000:
        return False
    with open(dest, 'wb') as f:
        f.write(data)
    return True


def setup_fonts(cache):
    os.makedirs(cache, exist_ok=True)
    meta_p = os.path.join(cache, 'fonts.json')
    if os.path.exists(meta_p):
        meta = json.load(open(meta_p))
        if all(os.path.exists(meta.get(k, '')) for k in ('xb', 'blk', 'b', 'sb')):
            return meta
    var = os.path.join(cache, 'Montserrat[wght].ttf')
    src, source = None, ''
    if os.path.exists(var) or _fetch(FONT_URL, var):
        src, source = var, 'Montserrat ExtraBold/Black (downloaded from github.com/google/fonts)'
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        cands = (glob.glob('/usr/share/fonts/**/Montserrat*.ttf', recursive=True) +
                 glob.glob(os.path.expanduser('~/Library/Fonts/Montserrat*.ttf')) +
                 glob.glob('/Library/Fonts/Montserrat*.ttf') + glob.glob('C:/Windows/Fonts/Montserrat*.ttf') +
                 [os.path.join(d, 'fonts', 'Montserrat.ttf') for d in
                  (here, os.path.join(here, 'claude-video-effects'), os.path.expanduser('~/claude-video-effects'),
                   '/home/claude/claude-video-effects')])
        cands = [c for c in cands if os.path.exists(c) and 'Italic' not in c]
        cands.sort(key=lambda c: (0 if 'wght' in c or c.endswith('Montserrat.ttf') else 1))
        if cands:
            src, source = cands[0], 'Montserrat (GitHub blocked; local copy %s)' % cands[0]
        else:
            for c in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/Library/Fonts/Arial Bold.ttf',
                      'C:/Windows/Fonts/arialbd.ttf'):
                if os.path.exists(c):
                    src, source = c, 'FALLBACK %s - Montserrat could not be downloaded or found' % os.path.basename(c)
                    break
    if not src:
        raise SystemExit('No usable bold font found.')
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    meta = {'source': source}
    for key, wght, fam in (('xb', 800, 'NR Montserrat ExtraBold'), ('blk', 900, 'NR Montserrat Black'),
                           ('b', 700, 'NR Montserrat Bold'), ('sb', 600, 'NR Montserrat SemiBold')):   # v8
        f = TTFont(src)
        if 'fvar' in f:
            loc = {a.axisTag: (clamp(wght, a.minValue, a.maxValue) if a.axisTag == 'wght' else a.defaultValue)
                   for a in f['fvar'].axes}
            f = instancer.instantiateVariableFont(f, loc)
        nm = f['name']
        nm.removeNames(platformID=1)
        for nid in (16, 17, 21, 22, 25):
            nm.removeNames(nameID=nid)
        for nid, val in ((1, fam), (2, 'Regular'), (3, fam + ';nr'), (4, fam), (6, fam.replace(' ', '-'))):
            nm.setName(val, nid, 3, 1, 0x409)
        if 'OS/2' in f:
            f['OS/2'].usWeightClass = 400
            f['OS/2'].fsSelection = (f['OS/2'].fsSelection & ~0b100001) | 0b1000000
        f['head'].macStyle = 0
        out = os.path.join(cache, fam.replace(' ', '') + '.ttf')
        f.save(out)
        meta[key], meta[key + '_fam'] = out, fam
    json.dump(meta, open(meta_p, 'w'))
    return meta


_FCACHE = {}
FONTS = {}


def font(key, em):
    k = (key, int(round(em)))
    if k not in _FCACHE:
        _FCACHE[k] = ImageFont.truetype(FONTS[key], k[1])
    return _FCACHE[k]


def tw(key, text, em):
    return font(key, em).getlength(text)


def cap_h(key, em):
    return -font(key, em).getbbox('H', anchor='ls')[1]


# ------------------------------------------------------------------ sprites (premultiplied BGRA float32)
def pil_to_pm(img):
    a = np.asarray(img.convert('RGBA'), np.float32) / 255.0
    pm = np.empty_like(a)
    pm[..., 0] = a[..., 2] * a[..., 3] * 255
    pm[..., 1] = a[..., 1] * a[..., 3] * 255
    pm[..., 2] = a[..., 0] * a[..., 3] * 255
    pm[..., 3] = a[..., 3]
    return pm


class Blitter:
    def __init__(self):
        self.min_y = 1e9          # topmost overlay pixel (progress bar excluded)
        self.top_hits = []

    def blit(self, frame, spr, x, y, mul=1.0, tag=''):
        if spr is None or mul <= 0.004:
            return None
        h, w = spr.shape[:2]
        x, y = int(round(x)), int(round(y))
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        if x1 <= x0 or y1 <= y0:
            return None
        s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
        a = s[..., 3:4] * mul
        if tag not in ('progress', 'card', 'header', 'explainer', 'nametag', 'cover'):     # v8f: the header's limit is Instagram's top 8 %               # v8b: the split-frame card starts at 6 % (asked for)
            rows = np.where(a[..., 0].max(1) > 0.02)[0]
            if len(rows):
                top = y0 + rows[0]
                if top < self.min_y:
                    self.min_y = top
                if top < TOP_SAFE:
                    self.top_hits.append((tag, int(top)))
        reg = frame[y0:y1, x0:x1].astype(np.float32)
        frame[y0:y1, x0:x1] = np.clip(s[..., :3] * mul + reg * (1 - a), 0, 255).astype(np.uint8)
        return (x0, y0, x1, y1)

    def blit_scaled(self, frame, spr, cx, cy, s, mul=1.0, tag=''):
        """spr scaled by s, its centre placed at (cx, cy)."""
        if spr is None:
            return None
        if abs(s - 1) > 1e-3:
            h, w = spr.shape[:2]
            nw, nh = max(1, int(round(w * s))), max(1, int(round(h * s)))
            spr = cv2.resize(spr, (nw, nh), interpolation=cv2.INTER_LINEAR if s > 1 else cv2.INTER_AREA)
        h, w = spr.shape[:2]
        return self.blit(frame, spr, cx - w / 2.0, cy - h / 2.0, mul, tag)


def text_sprite(runs, key, em, shadow=(0, 5, 9, 0.6, BLACK), pad=None, box=None, stroke=None):
    """runs = [(text, rgb), ...] on one line. Returns (pm sprite, info) where info has cap-box offsets.
    box = (rgb, alpha, padx, pady, radius) draws a rounded box behind the text."""
    f = font(key, em)
    full = ''.join(t for t, _ in runs)
    width = f.getlength(full)
    ch = cap_h(key, em)
    desc = 0.24 * em
    pad = pad if pad is not None else int(em * 0.35 + (shadow[2] * 2 if shadow else 0))
    bx = (box[2], box[3]) if box else (0, 0)
    Wd, Hd = int(width + 2 * pad + 2 * bx[0]) + 2, int(ch + desc + 2 * pad + 2 * bx[1]) + 2
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    ox, oy = pad + bx[0], pad + bx[1]
    if box:
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([pad, pad + 0.0, pad + width + 2 * bx[0], pad + ch + 2 * bx[1] + 0.10 * em],
                            box[4], fill=tuple(box[0]) + (int(255 * box[1]),))
    txt = Image.new('L', (Wd, Hd), 0)
    col = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    dt, dc = ImageDraw.Draw(txt), ImageDraw.Draw(col)
    x = ox
    for t, rgb in runs:
        if stroke:
            dc.text((x, oy + ch), t, font=f, fill=tuple(rgb) + (255,), anchor='ls', stroke_width=stroke[0],
                    stroke_fill=tuple(stroke[1]) + (255,))
            dt.text((x, oy + ch), t, font=f, fill=255, anchor='ls', stroke_width=stroke[0])
        else:
            dc.text((x, oy + ch), t, font=f, fill=tuple(rgb) + (255,), anchor='ls')
            dt.text((x, oy + ch), t, font=f, fill=255, anchor='ls')
        x += f.getlength(t)
    if shadow:
        dx, dy, blur, op, scol = shadow
        sh = txt.filter(ImageFilter.GaussianBlur(blur)) if blur else txt
        sh = sh.point(lambda v: int(v * op))
        sl = Image.new('RGBA', (Wd, Hd), tuple(scol) + (0,))
        sl.putalpha(Image.new('L', (Wd, Hd), 0))
        tmp = Image.new('RGBA', (Wd, Hd), tuple(scol) + (255,))
        shifted = Image.new('L', (Wd, Hd), 0)
        shifted.paste(sh, (dx, dy))
        tmp.putalpha(shifted)
        img = Image.alpha_composite(img, tmp)
    img = Image.alpha_composite(img, col)
    letters, acc = [], 0.0
    for i, chh in enumerate(full):
        nxt = f.getlength(full[:i + 1])
        if not chh.isspace():
            letters.append((ox + acc, ox + nxt))
        acc = nxt
    info = dict(w=Wd, h=Hd, cap_x0=ox, cap_y0=oy, text_w=width, cap_h=ch, em=em,
                mask=np.asarray(txt, np.float32) / 255.0, letters=letters)
    return pil_to_pm(img), info


# ------------------------------------------------------------------ icon library (drawn in code, 100x100 grid)
def _arc(cx, cy, r, a0, a1, n=None):
    n = n or max(6, int(abs(a1 - a0) / 7.5))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def _rr(x0, y0, x1, y1, r):
    pts = []
    pts += _arc(x1 - r, y0 + r, r, -90, 0, 6)
    pts += _arc(x1 - r, y1 - r, r, 0, 90, 6)
    pts += _arc(x0 + r, y1 - r, r, 90, 180, 6)
    pts += _arc(x0 + r, y0 + r, r, 180, 270, 6)
    return pts + [pts[0]]


def _wave(x0, x1, y, amp=4.0, per=20.0):
    n = int((x1 - x0) / 2)
    return [(x0 + (x1 - x0) * k / n, y + amp * math.sin(2 * math.pi * ((x1 - x0) * k / n) / per)) for k in range(n + 1)]


def _star(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for k in range(2 * n):
        r = r1 if k % 2 == 0 else r2
        a = math.radians(rot + 180.0 * k / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def _circ(cx, cy, r):
    return _arc(cx, cy, r, -90, 270, 40)


def S(c, pts, closed=False):
    pts = list(pts)
    if closed:
        pts = pts + [pts[0]]
    return ('S', c, pts)


def F(c, pts):
    return ('F', c, list(pts))


def FC(c, cx, cy, r):
    return ('F', c, _circ(cx, cy, r))


def FR(c, x0, y0, x1, y1, r):
    return ('F', c, _rr(x0, y0, x1, y1, r))


def T(c, x, y, txt, size):
    return ('T', c, (x, y, txt, size))


def _house(x0=14, x1=86, roof=14, eave=46, base=86, door=True, c='N'):
    cx = (x0 + x1) / 2
    out = [S(c, [(x0 - 6, eave + 4), (cx, roof), (x1 + 6, eave + 4)]),
           S(c, [(x0 + 6, eave - 4), (x0 + 6, base), (x1 - 6, base), (x1 - 6, eave - 4)])]
    if door:
        out.append(S('O', [(cx - 9, base), (cx - 9, base - 24), (cx + 9, base - 24), (cx + 9, base)]))
    return out


def _cloud():
    pts = _arc(30, 52, 12, 90, 270) + _arc(52, 40, 18, 200, 340) + _arc(72, 52, 12, 270, 450)
    return pts + [pts[0]]


ICONS = {
    'bed': [FR('O', 20, 36, 40, 47, 4), S('N', [(12, 28), (12, 82)]), S('N', _rr(12, 47, 88, 66, 5)),
            S('N', [(88, 66), (88, 82)]), S('N', [(12, 74), (88, 74)])],
    'bath': [S('N', [(8, 50), (92, 50)]), S('N', [(13, 50), (15, 64), (24, 74), (76, 74), (85, 64), (87, 50)]),
             S('N', [(26, 74), (22, 86)]), S('N', [(74, 74), (78, 86)]), S('N', [(22, 50), (22, 24), (30, 16), (40, 22)]),
             FC('O', 41, 32, 3.2), FC('O', 47, 40, 3.2), S('O', [(24, 61), (76, 61)])],
    'car': [S('N', [(8, 64), (8, 52), (20, 47), (31, 32), (69, 32), (80, 47), (92, 52), (92, 64), (8, 64)]),
            S('N', [(26, 47), (74, 47)]), S('N', [(50, 33), (50, 47)]), S('N', _circ(28, 68, 9)), S('N', _circ(72, 68, 9)),
            FC('O', 28, 68, 3.5), FC('O', 72, 68, 3.5)],
    'garage': [S('N', [(6, 42), (50, 14), (94, 42)]), S('N', [(16, 36), (16, 88)]), S('N', [(84, 36), (84, 88)]),
               S('N', [(28, 88), (28, 52), (72, 52), (72, 88)]), S('O', [(28, 64), (72, 64)]), S('O', [(28, 76), (72, 76)])],
    'pool': [S('N', [(32, 62), (32, 22)] + _arc(40, 22, 8, 180, 300)), S('N', [(56, 62), (56, 22)] + _arc(64, 22, 8, 180, 300)),
             S('N', [(32, 34), (56, 34)]), S('N', [(32, 48), (56, 48)]), S('O', _wave(10, 90, 72)), S('O', _wave(10, 90, 86))],
    'garden': [F('O', _circ(50, 38, 25)), S('N', _circ(50, 38, 25)), S('N', [(50, 90), (50, 56)]),
               S('N', [(50, 72), (62, 62)]), S('N', [(50, 66), (40, 58)]), S('N', [(26, 90), (74, 90)])],
    'kitchen': [S('N', _rr(20, 46, 80, 84, 7)), S('N', [(12, 46), (88, 46)]), S('N', [(42, 38), (58, 38)]),
                S('N', [(20, 58), (10, 58)]), S('N', [(80, 58), (90, 58)]),
                S('O', [(36, 30), (40, 24), (36, 18), (40, 12)]), S('O', [(52, 30), (56, 24), (52, 18), (56, 12)]),
                S('O', [(68, 30), (72, 24), (68, 18), (72, 12)])],
    'sofa': [S('N', _rr(20, 28, 80, 56, 8)), S('N', _rr(6, 46, 22, 76, 6)), S('N', _rr(78, 46, 94, 76, 6)),
             S('N', [(22, 58), (78, 58)]), S('N', [(14, 76), (14, 86)]), S('N', [(86, 76), (86, 86)]),
             FR('O', 26, 34, 48, 52, 5)],
    'school': [S('N', [(12, 44), (50, 22), (88, 44)]), S('N', [(20, 40), (20, 88), (80, 88), (80, 40)]),
               S('N', [(50, 22), (50, 6)]), F('O', [(50, 6), (66, 10), (50, 15)]), S('O', [(42, 88), (42, 66), (58, 66), (58, 88)]),
               S('N', _circ(50, 46, 6))],
    'beach': [F('O', _arc(50, 50, 18, 180, 360) + [(32, 50)]), S('O', _arc(50, 50, 18, 180, 360)),
              S('N', [(10, 50), (90, 50)]), S('N', _wave(10, 90, 64, 3, 26)), S('N', _wave(18, 82, 78, 3, 26))],
    'shops': [S('N', _rr(16, 34, 84, 90, 7)), S('N', [(36, 46), (36, 30)] + _arc(50, 30, 14, 180, 360) + [(64, 46)]),
              FC('O', 36, 48, 4), FC('O', 64, 48, 4), S('O', [(30, 70), (70, 70)])],
    'park': [S('N', [(16, 38), (84, 38)]), S('N', [(16, 50), (84, 50)]), S('N', [(10, 62), (90, 62)]),
             S('N', [(24, 38), (24, 82)]), S('N', [(76, 38), (76, 82)]), F('O', _circ(84, 18, 9)), S('N', _circ(84, 18, 9))],
    'sun': [F('O', _circ(50, 50, 17)), S('O', _circ(50, 50, 17))] +
           [S('N', [(50 + 26 * math.cos(math.radians(a)), 50 + 26 * math.sin(math.radians(a))),
                    (50 + 38 * math.cos(math.radians(a)), 50 + 38 * math.sin(math.radians(a)))]) for a in range(0, 360, 45)],
    'rain': [S('N', _cloud()), S('O', [(34, 72), (30, 82)]), S('O', [(52, 72), (48, 82)]), S('O', [(70, 72), (66, 82)])],
    'solar': [F('O', [(18, 28), (82, 28), (90, 64), (10, 64)]), S('N', [(18, 28), (82, 28), (90, 64), (10, 64)], True),
              S('N', [(50, 28), (50, 64)]), S('N', [(14, 46), (86, 46)]), S('N', [(34, 28), (30, 64)]),
              S('N', [(66, 28), (70, 64)]), S('N', [(50, 64), (50, 84)]), S('N', [(36, 84), (64, 84)])],
    'aircon': ([S('N', [(50 + 38 * math.cos(math.radians(a)), 50 + 38 * math.sin(math.radians(a))),
                        (50 - 38 * math.cos(math.radians(a)), 50 - 38 * math.sin(math.radians(a)))]) for a in (90, 30, 150)] +
               [S('O', [(50 + 26 * math.cos(math.radians(a)) + 9 * math.cos(math.radians(a + 120)),
                         50 + 26 * math.sin(math.radians(a)) + 9 * math.sin(math.radians(a + 120))),
                        (50 + 34 * math.cos(math.radians(a)), 50 + 34 * math.sin(math.radians(a))),
                        (50 + 26 * math.cos(math.radians(a)) + 9 * math.cos(math.radians(a - 120)),
                         50 + 26 * math.sin(math.radians(a)) + 9 * math.sin(math.radians(a - 120)))]) for a in range(30, 390, 60)]),
    'ruler': [S('N', [(12, 62), (62, 12), (88, 38), (38, 88)], True)] +
             [S('O', [(12 + 50 * u, 62 - 50 * u), (12 + 50 * u + (9 if k % 2 else 15) * 0.707,
                                                   62 - 50 * u + (9 if k % 2 else 15) * 0.707)])
              for k, u in enumerate((0.2, 0.35, 0.5, 0.65, 0.8))],
    'pin': [S('N', _arc(50, 40, 24, 150, 390) + [(50, 90)], True), F('O', _circ(50, 40, 9))],
    'dollar': [S('N', _circ(50, 50, 38)), T('O', 50, 52, '$', 58)],
    'coins': [S('N', _rr(20, 64, 72, 80, 8)), S('N', _rr(20, 48, 72, 64, 8)), S('N', _rr(20, 32, 72, 48, 8)),
              F('O', _circ(74, 30, 14)), S('N', _circ(74, 30, 14))],
    'percent': [S('N', _circ(30, 30, 11)), S('N', _circ(70, 70, 11)), S('O', [(78, 16), (22, 84)])],
    'sold': [F('O', [(8, 32), (66, 32), (92, 56), (66, 80), (8, 80)]),
             S('N', [(8, 32), (66, 32), (92, 56), (66, 80), (8, 80)], True), S('N', _circ(78, 56, 4)),
             T('N', 38, 57, 'SOLD', 16)],
    'calendar': [S('N', _rr(12, 22, 88, 88, 7)), S('N', [(12, 40), (88, 40)]), S('N', [(32, 12), (32, 30)]),
                 S('N', [(68, 12), (68, 30)]), FC('O', 30, 56, 4.5), FC('O', 50, 56, 4.5), FC('O', 70, 56, 4.5),
                 FC('O', 30, 72, 4.5), FR('O', 42, 64, 78, 80, 4)],
    'key': [S('N', _circ(28, 50, 17)), F('O', _circ(28, 50, 6)), S('N', [(45, 50), (90, 50)]),
            S('N', [(76, 50), (76, 64)]), S('N', [(88, 50), (88, 62)])],
    'door': [S('N', [(24, 88), (24, 12), (76, 12), (76, 88)]), FC('O', 64, 54, 4.5), S('O', _rr(34, 22, 66, 44, 3)),
             S('N', [(12, 88), (88, 88)])],
    'clipboard': [S('N', _rr(18, 18, 82, 90, 7)), FR('O', 36, 10, 64, 26, 5), S('N', [(32, 44), (68, 44)]),
                  S('N', [(32, 58), (68, 58)]), S('O', [(32, 72), (40, 80), (56, 66)])],
    'handshake': [S('N', _rr(4, 36, 16, 62, 3)), S('O', _rr(84, 36, 96, 62, 3)),
                  S('N', [(16, 42), (34, 40), (50, 32), (68, 42), (60, 48)]),
                  S('O', [(84, 42), (68, 40), (54, 50), (46, 58)]),
                  S('N', [(16, 58), (30, 64), (40, 72), (48, 72)]), S('N', [(36, 58), (46, 68)]),
                  S('N', [(44, 52), (54, 62)]), S('N', [(52, 48), (60, 56)])],
    'people': [S('N', _circ(20, 44, 8.5)), S('N', _arc(20, 82, 15, 180, 360)),
               S('N', _circ(80, 44, 8.5)), S('N', _arc(80, 82, 15, 180, 360)),
               F('O', _circ(50, 32, 11)), S('N', _circ(50, 32, 11)), S('O', _arc(50, 84, 21, 180, 360))],
    'houses': [S('N', [(2, 60), (22, 42), (42, 60)]), S('N', [(8, 56), (8, 88), (36, 88), (36, 56)]),
               S('O', [(44, 48), (70, 18), (96, 48)]), S('N', [(50, 44), (50, 88), (90, 88), (90, 44)]),
               S('O', [(62, 88), (62, 66), (78, 66), (78, 88)])],
    'badge': [F('O', _circ(50, 40, 27)), S('N', _circ(50, 40, 27)),
              S('N', [(36, 63), (28, 92), (40, 86), (46, 94), (50, 68)]),
              S('N', [(64, 63), (72, 92), (60, 86), (54, 94), (50, 68)]), T('N', 50, 42, '1', 36)],
    'house_tag': _house(8, 66, 20, 48, 84, door=False) + [
        F('O', [(54, 56), (78, 56), (92, 70), (78, 84), (54, 84)]),
        S('N', [(54, 56), (78, 56), (92, 70), (78, 84), (54, 84)], True), FC('N', 79, 70, 3.2)],
    'arrow_up': [S('N', [(10, 82), (36, 54), (54, 66), (86, 30)]), S('O', [(64, 28), (88, 28), (88, 52)]),
                 S('N', [(10, 90), (90, 90)])],
    'sparkle_house': _house(10, 74, 24, 54, 88) + [F('O', _star(82, 18, 12, 4, 4)), F('O', _star(92, 42, 6, 2, 4)),
                                                   F('O', _star(14, 20, 6, 2, 4))],
    'house': _house(),
    'clock': [S('N', _circ(50, 50, 38)), S('O', [(50, 50), (50, 26)]), S('O', [(50, 50), (68, 60)]), FC('N', 50, 50, 4.5)],
    'chart': [S('N', [(8, 88), (92, 88)]), S('N', _rr(16, 58, 32, 88, 3)), S('N', _rr(42, 40, 58, 88, 3)),
              FR('O', 68, 20, 84, 88, 3), S('N', _rr(68, 20, 84, 88, 3))],
    'bank': [S('N', [(10, 36), (50, 12), (90, 36), (10, 36)]), FC('O', 50, 27, 4.5), S('N', [(20, 44), (20, 76)]),
             S('N', [(40, 44), (40, 76)]), S('N', [(60, 44), (60, 76)]), S('N', [(80, 44), (80, 76)]),
             S('N', [(10, 84), (90, 84)])],
    'document': [S('N', [(22, 10), (60, 10), (80, 30), (80, 90), (22, 90), (22, 10)]), S('N', [(60, 10), (60, 30), (80, 30)]),
                 S('O', [(34, 48), (68, 48)]), S('O', [(34, 62), (68, 62)]), S('O', [(34, 76), (56, 76)])],
    'search': [S('N', _circ(42, 42, 25)), S('O', [(61, 61), (88, 88)]), S('N', _arc(42, 42, 14, 200, 260))],
    'phone': [S('N', _rr(28, 8, 72, 92, 9)), S('N', [(43, 18), (57, 18)]), FC('O', 50, 80, 5)],
    'star': [F('O', _star(50, 52, 40, 17)), S('N', _star(50, 52, 40, 17), True)],
    'heart': [F('O', [(50 + 2.3 * 16 * math.sin(t) ** 3,
                       48 - 2.3 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))
                      for t in np.linspace(0, 2 * math.pi, 60)]),
              S('N', [(50 + 2.3 * 16 * math.sin(t) ** 3,
                       48 - 2.3 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))
                      for t in np.linspace(0, 2 * math.pi, 60)])],
    'bulb': [S('N', [(40, 70)] + _arc(50, 38, 24, 155, 385) + [(60, 70)]), S('N', [(40, 70), (60, 70)]),
             S('N', [(42, 80), (58, 80)]), S('N', [(46, 90), (54, 90)]), S('O', [(42, 46), (50, 56), (58, 46)])],
    'check': [S('N', _circ(50, 50, 38)), S('O', [(31, 52), (45, 66), (71, 37)])],
    'camera': [S('N', _rr(10, 30, 90, 82, 8)), S('N', [(32, 30), (39, 18), (61, 18), (68, 30)]),
               S('O', _circ(50, 56, 15)), FC('O', 78, 42, 3.5)],
    'roller': [S('N', _rr(12, 12, 72, 34, 7)), S('N', [(72, 23), (86, 23), (86, 46), (50, 52), (50, 64)]),
               FR('O', 43, 64, 57, 92, 5)],
    'tools': [S('N', _rr(12, 14, 52, 32, 4)), S('N', [(32, 32), (32, 90)]), S('O', [(58, 90), (76, 44)]),
              S('O', _arc(80, 32, 13, 140, 400))],
    'paw': [F('N', [(50 + 20 * math.cos(t), 66 + 15 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)]),
            FC('O', 24, 44, 8), FC('O', 40, 28, 8), FC('O', 60, 28, 8), FC('O', 76, 44, 8)],
    'plane': [S('N', [(10, 64), (82, 30), (92, 32), (86, 42), (22, 70), (10, 64)]), S('O', [(48, 47), (36, 24), (46, 22), (62, 40)]),
              S('O', [(54, 58), (64, 80), (72, 78), (68, 52)]), S('N', [(20, 64), (12, 52)])],
    'bus': [S('N', _rr(18, 10, 82, 80, 9)), S('O', _rr(26, 20, 74, 46, 3)), FC('O', 30, 64, 4.5), FC('O', 70, 64, 4.5),
            S('N', [(28, 80), (28, 90)]), S('N', [(72, 80), (72, 90)])],
    'medical': [S('N', _rr(14, 14, 86, 86, 12)), F('O', [(42, 26), (58, 26), (58, 42), (74, 42), (74, 58), (58, 58), (58, 74),
                                                        (42, 74), (42, 58), (26, 58), (26, 42), (42, 42)])],
}
ICONS['badge2'] = ICONS['badge'][:-1] + [T('N', 50, 42, '2', 36)]
ICONS['badge3'] = ICONS['badge'][:-1] + [T('N', 50, 42, '3', 36)]
ICON_NAMES = {'houses': 'two houses / stand out', 'badge': 'badge / tip 1', 'badge2': 'badge / tip 2',
              'badge3': 'badge / tip 3', 'bed': 'bed', 'bath': 'bath', 'car': 'car', 'garage': 'garage', 'pool': 'pool', 'garden': 'garden / tree',
              'kitchen': 'kitchen', 'sofa': 'sofa / living', 'school': 'school', 'beach': 'beach / waves',
              'shops': 'shops / bag', 'park': 'park', 'sun': 'sun (dry season)', 'rain': 'rain (wet season)',
              'solar': 'solar panel', 'aircon': 'air-con', 'ruler': 'ruler / land', 'pin': 'map pin / suburb',
              'dollar': 'dollar / price', 'coins': 'coins / deposit', 'percent': 'percent / rates', 'sold': 'SOLD tag',
              'calendar': 'calendar / days', 'key': 'key / open home', 'door': 'door / inspection',
              'clipboard': 'clipboard / appraisal', 'handshake': 'handshake / settlement', 'people': 'people / buyers',
              'house_tag': 'house + tag / sellers', 'arrow_up': 'arrow up / offers', 'sparkle_house': 'sparkle house',
              'house': 'house / property', 'clock': 'clock / time', 'chart': 'chart / market', 'bank': 'bank / finance',
              'document': 'document / contract', 'search': 'search', 'phone': 'phone / call', 'star': 'star / reviews',
              'heart': 'heart / dream home', 'bulb': 'bulb / tip', 'check': 'check / ready', 'camera': 'camera / photos',
              'roller': 'paint roller / reno', 'tools': 'tools / repairs', 'paw': 'paw / pets', 'plane': 'plane / airport',
              'bus': 'bus / transport', 'medical': 'medical / hospital'}

ICON_SW, ICON_OW = 7.0, 3.4         # stroke weight, white outline (100-unit grid)
_ICACHE = {}


def _plen(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts[:-1], pts[1:]))


def _cut(pts, L):
    out, acc = [pts[0]], 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if acc + d >= L:
            u = (L - acc) / d if d else 0
            out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
            return out
        out.append(b)
        acc += d
    return out


def render_icon(key, px, prog=1.0, t=None):
    """flat line icon, Orange/Navy, white outline, one stroke weight. prog<1 = stroke draw-on;
    t = seconds into the hold loop (icon-specific animation)."""
    ck = (key, px, round(prog, 3))
    if t is None and ck in _ICACHE:
        return _ICACHE[ck]
    ss = 3 if t is None and px <= 200 else 2
    Sz = px * ss
    k = Sz / 100.0
    col = {'N': NAVY, 'O': ORANGE}
    prims = loop_prims(key, ICONS[key], t)
    strokes = [p for p in prims if p[0] == 'S']
    parts = []                                       # v5: every stroke draws at the same time (no lone pieces)
    for p in strokes:
        if prog >= 1:
            parts.append((p[1], p[2]))
        elif prog > 0:
            parts.append((p[1], _cut(p[2], max(0.5, _plen(p[2]) * (0.3 + 0.7 * prog)))))   # recognisable from frame 1
    fa = 1.0 if prog >= 0.5 else 0.0                 # fills / digits appear solid, never half-transparent
    sw, ow = ICON_SW * k, ICON_OW * k
    base = Image.new('RGBA', (Sz, Sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)

    def poly(dd, pts, fill, width):
        pp = [(x * k, y * k) for x, y in pts]
        if len(pp) >= 2:
            dd.line(pp, fill=fill, width=int(round(width)), joint='curve')
        r = width / 2.0
        for x, y in (pp[0], pp[-1]):
            dd.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    # 1 white outline under everything
    for c, pts in parts:
        poly(d, pts, (255, 255, 255, 255), sw + 2 * ow)
    if fa > 0:
        fl = Image.new('RGBA', (Sz, Sz), (0, 0, 0, 0))
        df = ImageDraw.Draw(fl)
        for p in prims:
            if p[0] == 'F':
                pp = [(x * k, y * k) for x, y in p[2]]
                df.line(pp + [pp[0]], fill=(255, 255, 255, 255), width=int(round(2 * ow)), joint='curve')
                df.polygon(pp, fill=col[p[1]] + (255,))
            elif p[0] == 'T':
                x, y, txt, size = p[2]
                fnt = font('blk', size * k)
                df.text((x * k, y * k), txt, font=fnt, fill=col[p[1]] + (255,), anchor='mm',
                        stroke_width=int(round(ow * 0.9)), stroke_fill=(255, 255, 255, 255))
        if fa < 1:
            fl.putalpha(fl.getchannel('A').point(lambda v: int(v * fa)))
        base = Image.alpha_composite(base, fl)
        d = ImageDraw.Draw(base)
    for c, pts in parts:
        poly(d, pts, col[c] + (255,), sw)
    img = base.resize((px, px), Image.LANCZOS)
    if t is None:
        _ICACHE[ck] = img
    return img


def icon_sheet(path):
    keys = list(ICONS)
    cols, cw, chh = 7, 230, 270
    rows = int(math.ceil(len(keys) / float(cols)))
    sheet = Image.new('RGB', (cols * cw + 40, rows * chh + 150), (0xC9, 0xCF, 0xD4))
    d = ImageDraw.Draw(sheet)
    d.text((sheet.width / 2, 62), 'North Realty icon library  -  %d icons (%s)' % (len(keys), VERSION),
           font=font('blk', 40), fill=NAVY, anchor='mm')
    for i, kk in enumerate(keys):
        x, y = 20 + (i % cols) * cw, 120 + (i // cols) * chh
        d.rounded_rectangle([x + 10, y + 6, x + cw - 10, y + chh - 12], 22, fill=(0xB4, 0xBC, 0xC3))
        im = render_icon(kk, 160)
        sheet.paste(im, (int(x + (cw - 160) / 2), y + 22), im)
        d.text((x + cw / 2, y + 214), kk, font=font('blk', 24), fill=NAVY, anchor='mm')
        d.text((x + cw / 2, y + 240), ICON_NAMES.get(kk, ''), font=font('xb', 17), fill=(0x33, 0x44, 0x50), anchor='mm')
    sheet.save(path, quality=92)
    return len(keys)


# keyword map: (phrases, icon, label, priority)  priority 1 = feature, 2 = concept, 3 = generic
VISUAL_MAP = [
    (['other properties', 'other property', 'other homes', 'other houses', 'stand out'], 'houses', 'STAND OUT', 1),
    (['get offers', 'more offers', 'multiple offers', 'offer'], 'arrow_up', 'MORE OFFERS', 1),
    (['buyer'], 'people', 'BUYERS', 1),
    (['first', 'firstly', 'number one', 'tip one'], 'badge', 'TIP 1', 1),
    (['second', 'secondly', 'number two', 'tip two'], 'badge2', 'TIP 2', 1),
    (['third', 'thirdly', 'number three', 'tip three'], 'badge3', 'TIP 3', 1),
    (['first home buyers', 'first home buyer', 'first home'], 'key', 'FIRST HOME', 1),
    (['days on market'], 'calendar', 'DAYS ON MARKET', 1),
    (['open home', 'open homes', 'open house'], 'key', 'OPEN HOME', 1),
    (['dry season'], 'sun', 'DRY SEASON', 1),
    (['wet season', 'build up', 'build-up', 'cyclone', 'rain', 'storm'], 'rain', 'WET SEASON', 1),
    (['air conditioning', 'air conditioned', 'air-con', 'aircon', 'split system', 'ducted'], 'aircon', 'AIR-CON', 1),
    (['solar panels', 'solar'], 'solar', 'SOLAR', 1),
    (['bedroom', 'bed'], 'bed', 'BEDROOM', 1),
    (['bathroom', 'bath', 'ensuite', 'toilet', 'shower'], 'bath', 'BATHROOM', 1),
    (['car space', 'carport', 'car', 'parking'], 'car', 'CAR SPACE', 1),
    (['garage', 'shed', 'workshop'], 'garage', 'GARAGE', 1),
    (['swimming pool', 'pool', 'swimming'], 'pool', 'POOL', 1),
    (['backyard', 'garden', 'yard', 'lawn', 'landscaping', 'tree', 'greenery'], 'garden', 'GARDEN', 1),
    (['kitchen', 'benchtop', 'cooking'], 'kitchen', 'KITCHEN', 1),
    (['living room', 'living area', 'family room', 'living', 'lounge', 'sofa', 'couch'], 'sofa', 'LIVING', 1),
    (['school'], 'school', 'SCHOOLS', 1),
    (['water views', 'waterfront', 'beach', 'ocean', 'marina', 'esplanade', 'sea'], 'beach', 'BEACH', 1),
    (['shopping centre', 'shopping', 'shops', 'mall', 'cafe'], 'shops', 'SHOPS', 1),
    (['playground', 'park', 'reserve'], 'park', 'PARK', 1),
    (['land size', 'square metres', 'square meters', 'sqm', 'acre', 'hectare', 'block', 'land'], 'ruler', 'LAND SIZE', 1),
    (['just sold', 'sold'], 'sold', 'SOLD', 1),
    (['inspection', 'inspect', 'viewing'], 'door', 'INSPECTION', 1),
    (['keys', 'key', 'move in', 'moving in'], 'key', 'KEYS', 2),
    (['appraisal', 'valuation'], 'clipboard', 'APPRAISAL', 1),
    (['settlement', 'settle', 'settled'], 'handshake', 'SETTLEMENT', 1),
    (['deposit', 'savings'], 'coins', 'DEPOSIT', 1),
    (['interest rate', 'rate', 'percent'], 'percent', 'RATES', 1),
    (['price', 'value', 'worth', 'budget', 'asking'], 'dollar', 'PRICE', 2),
    (['mortgage', 'loan', 'finance', 'pre-approval', 'preapproval', 'lender', 'bank', 'borrowing'], 'bank', 'FINANCE', 2),
    (['contract', 'paperwork', 'cooling off'], 'document', 'CONTRACT', 2),
    (['rental yield', 'investment', 'investor', 'market', 'yield'], 'chart', 'MARKET', 2),
    (['well-presented', 'well presented'], 'sparkle_house', 'WELL-PRESENTED', 1),
    (['presenting', 'presentation', 'presented', 'styling', 'staging', 'declutter'], 'sparkle_house', 'WELL-PRESENTED', 1),
    (['families', 'family', 'tenant'], 'people', 'FAMILIES', 2),
    (['seller', 'selling', 'sell', 'listing'], 'house_tag', 'SELLING', 2),
    (['capital growth', 'growth', 'demand', 'increase'], 'arrow_up', 'GROWTH', 2),
    (['review', 'five star', '5 star', 'rating'], 'star', 'REVIEWS', 2),
    (['tip', 'advice', 'hack'], 'bulb', 'TIP', 2),
    (['photo', 'photography', 'picture'], 'camera', 'PHOTOS', 2),
    (['renovation', 'renovated', 'renovate', 'fresh paint', 'paint', 'painting'], 'roller', 'RENOVATION', 2),
    (['repair', 'maintenance', 'handyman'], 'tools', 'REPAIRS', 2),
    (['pet friendly', 'pet', 'dog'], 'paw', 'PET FRIENDLY', 2),
    (['airport', 'flight'], 'plane', 'AIRPORT', 2),
    (['public transport', 'transport', 'bus'], 'bus', 'TRANSPORT', 2),
    (['hospital', 'medical'], 'medical', 'HOSPITAL', 2),
    (['dream home', 'dream', 'love'], 'heart', 'DREAM HOME', 3),
    (['quick', 'quickly', 'fast', 'minutes'], 'clock', 'FAST', 3),
    (['call me', 'give me a call', 'call', 'phone'], 'phone', 'CALL ME', 3),
    (['property', 'house', 'home'], 'house', 'PROPERTY', 3),
]
PHOTO_ICON = {'bedroom': 'bed', 'bed': 'bed', 'master': 'bed', 'bathroom': 'bath', 'ensuite': 'bath', 'bath': 'bath',
              'kitchen': 'kitchen', 'living': 'sofa', 'lounge': 'sofa', 'family': 'sofa', 'garden': 'garden',
              'yard': 'garden', 'backyard': 'garden', 'pool': 'pool', 'garage': 'garage', 'carport': 'car',
              'front': 'house', 'facade': 'house', 'exterior': 'house', 'street': 'house', 'house': 'house',
              'aerial': 'pin', 'view': 'beach', 'beach': 'beach', 'solar': 'solar', 'patio': 'garden',
              'deck': 'garden', 'alfresco': 'garden', 'laundry': 'bath', 'dining': 'kitchen'}


def stem(t):
    t = t.lower().strip("'")
    if len(t) > 4 and t.endswith('ies'):
        return t[:-3] + 'y'
    if len(t) > 3 and t.endswith('s') and not t.endswith('ss'):
        return t[:-1]
    return t


# ------------------------------------------------------------------ media helpers
def probe(path):
    out, _ = run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path])
    j = json.loads(out)
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None)
    if v is None:
        raise SystemExit('No video stream in %s' % path)
    rot = 0
    for sd in v.get('side_data_list', []) or []:
        if 'rotation' in sd:
            rot = int(round(float(sd['rotation'])))
    if 'rotate' in (v.get('tags') or {}):
        rot = int(v['tags']['rotate'])
    w, h = int(v['width']), int(v['height'])
    sar = v.get('sample_aspect_ratio', '1:1')
    if sar and sar not in ('1:1', '0:1', 'N/A'):
        n, d = map(int, sar.split(':'))
        w = int(round(w * n / d))
    if abs(rot) % 180 == 90:
        w, h = h, w
    fr = v.get('avg_frame_rate', '0/0')
    if fr in ('0/0', '', None):
        fr = v.get('r_frame_rate', '30/1')
    fps = Fraction(fr).limit_denominator(1001)
    if fps <= 5 or fps > 120:
        fps = Fraction(30)
    dur = float(j['format'].get('duration') or v.get('duration') or 0)
    return dict(w=w, h=h, rot=rot, fps=fps, dur=dur, has_audio=a is not None)


class FrameReader:
    def __init__(self, path, size=(W, H)):
        self.n = size[0] * size[1] * 3
        self.shape = (size[1], size[0], 3)
        vf = [] if size == (W, H) else ['-vf', 'scale=%d:%d:flags=area' % size]
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, *vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                                   '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)

    def read(self):
        b = self.p.stdout.read(self.n)
        if len(b) < self.n:
            return None
        return np.frombuffer(b, np.uint8).reshape(self.shape)

    def close(self):
        try:
            self.p.stdout.close()
            self.p.kill()
            self.p.wait()
        except Exception:
            pass


def grab(path, t, size=(W, H)):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % max(0, t), '-i', path, '-frames:v', '1',
                          '-vf', 'scale=%d:%d' % size, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                         stdout=subprocess.PIPE).stdout
    if len(out) < size[0] * size[1] * 3:
        return None
    return np.frombuffer(out[:size[0] * size[1] * 3], np.uint8).reshape(size[1], size[0], 3)


# ------------------------------------------------------------------ 1. normalise
def normalise(src, info, out):
    w, h, fps = info['w'], info['h'], info['fps']
    ar = w / float(h)
    if abs(ar / (9 / 16.) - 1) < 0.03:
        up = max(W / float(w), H / float(h)) > 1.001
        sharp = ',unsharp=5:5:0.6:5:5:0.0' if up else ''
        fc = ("[0:v]scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d%s,setsar=1,"
              "fps=%s,format=yuv420p[v]" % (W, H, W, H, sharp, fps))
        mode = 'cover-crop'
    else:
        up = min(W / float(w), H / float(h)) > 1.001
        sharp = ',unsharp=5:5:0.6:5:5:0.0' if up else ''
        fc = ("[0:v]split=2[a][b];[a]scale=%d:%d:force_original_aspect_ratio=increase:flags=bicubic,crop=%d:%d,"
              "gblur=sigma=45,eq=brightness=-0.05:saturation=0.9[bg];[b]scale=%d:%d:force_original_aspect_ratio="
              "decrease:flags=lanczos%s[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,fps=%s,format=yuv420p[v]"
              % (W, H, W, H, W, H, sharp, fps))
        mode = 'blur-fill'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src]
    if info['has_audio']:
        amap = ['-map', '0:a:0']
    else:
        cmd += ['-f', 'lavfi', '-t', '%.3f' % info['dur'], '-i', 'anullsrc=r=48000:cl=stereo']
        amap = ['-map', '1:a:0']
    cmd += ['-filter_complex', fc, '-map', '[v]', *amap, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12',
            '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', out]
    run(cmd)
    return mode, up


# ------------------------------------------------------------------ 1b. v8e voice only: noise removal
DF_URL = ('https://github.com/Rikorose/DeepFilterNet/releases/download/v0.5.6/'
          'deep-filter-0.5.6-x86_64-unknown-linux-musl')
DF_SHA = '70775e251eee44c0f2451a1e833326cf8bcbbe304d3e7cd12851e6fce72ef7da'
VOICE_GATE = 'agate=threshold=0.008:ratio=6:range=0.001:attack=6:release=220:knee=3'


def _deep_filter_bin(cache):
    for c in (os.environ.get('NR_DEEPFILTER'), shutil.which('deep-filter'), os.path.join(cache, 'deep-filter')):
        if c and os.path.exists(c):
            return c
    dst = os.path.join(cache, 'deep-filter')
    try:                                         # DeepFilterNet 3 (official release, pinned + hash-checked)
        os.makedirs(cache, exist_ok=True)
        run(['curl', '-sSL', '-o', dst + '.part', DF_URL])
        h = hashlib.sha256(open(dst + '.part', 'rb').read()).hexdigest()
        if h != DF_SHA:
            os.remove(dst + '.part')
            return None
        os.rename(dst + '.part', dst)
        os.chmod(dst, 0o755)
        return dst
    except Exception:
        return None


def denoise_voice(wav48, work, cache):
    """v8e: only his voice. DeepFilterNet 3 at full strength (attenuation limit 100 dB, delay-compensated) on the
    original audio, BEFORE transcription and cuts; then high-pass 70 Hz + gentle de-esser. (The soft noise gate
    goes on the final mix.) Fallback: ffmpeg highpass 80 Hz + afftdn 20 dB + gate + de-esser."""
    mono = os.path.join(work, 'voice_raw48.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', wav48, '-ac', '1', '-ar', '48000', mono])
    out_dir = os.path.join(work, 'df')
    os.makedirs(out_dir, exist_ok=True)
    method = None
    try:                                         # 1) python package (pip install deepfilternet), if torch is there
        from df.enhance import enhance, init_df, load_audio, save_audio
        model, st, _ = init_df()
        audio, _ = load_audio(mono, sr=st.sr())
        save_audio(os.path.join(out_dir, 'voice_raw48.wav'), enhance(model, st, audio, atten_lim_db=None), st.sr())
        method = 'DeepFilterNet 3 (python package), full strength'
    except Exception:
        b = _deep_filter_bin(cache)
        if b:
            try:
                run([b, '-D', '-a', '100', '-o', out_dir, mono])
                method = 'DeepFilterNet 3 (official deep-filter 0.5.6 CLI), full strength: -a 100 dB, -D'
            except Exception:
                method = None
    den = os.path.join(out_dir, 'voice_raw48.wav')
    if method and os.path.exists(den):
        run(['ffmpeg', '-v', 'error', '-y', '-i', den, '-af', 'highpass=f=70,deesser=i=0.2:m=0.5:f=0.5',
             '-ac', '2', '-ar', '48000', wav48])
        return method + ' + highpass 70 Hz + de-esser (i 0.2), gate on the final mix'
    run(['ffmpeg', '-v', 'error', '-y', '-i', mono, '-af', 'highpass=f=80,afftdn=nr=20:nf=-40:tn=1,' + VOICE_GATE +
         ',deesser=i=0.2', '-ac', '2', '-ar', '48000', wav48])
    return 'ffmpeg fallback: highpass 80 Hz + afftdn 20 dB + noise gate + de-esser'


# ------------------------------------------------------------------ 2. transcribe
def transcribe(wav16, model_name):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'av>=11,<16', 'faster-whisper'], check=True)
        from faster_whisper import WhisperModel
    model = None
    for name in (model_name, 'base.en', 'base'):
        try:
            model = WhisperModel(name, device='cpu', compute_type='int8')
            break
        except Exception as e:
            log('  (whisper model %s unavailable: %s)' % (name, str(e)[:80]))
    if model is None:
        raise SystemExit('No whisper model could be loaded.')
    segs, _ = model.transcribe(wav16, language='en', word_timestamps=True, beam_size=5,
                               initial_prompt=BRAND_PROMPT, condition_on_previous_text=False, vad_filter=False)
    words = []
    for s in segs:
        for w in (s.words or []):
            t = w.word.strip()
            if not t:
                continue
            if words and (t.startswith('-') or words[-1]['w'].endswith('-')) and w.start - words[-1]['e'] < 0.3:
                words[-1]['w'] += t
                words[-1]['e'] = max(words[-1]['e'], float(w.end))
                continue
            words.append(dict(w=t, s=float(w.start), e=float(max(w.end, w.start + 0.04))))
    return words


def core(t):
    return re.sub(r"[^\w'%$.-]", '', t).strip('.').lower()


def _repl(orig, new):
    m = re.match(r"^(\W*)(.*?)([^\w%]*)$", orig)
    return m.group(1) + new + m.group(3)


def fix_brand_words(words):
    fixes = []
    singles = {s.lower(): s for s in SUBURBS if ' ' not in s}
    doubles = {s.lower(): s for s in SUBURBS if ' ' in s}
    i = 0
    while i < len(words):
        c = core(words[i]['w'])
        n = core(words[i + 1]['w']) if i + 1 < len(words) else ''
        if c == 'north' and n in ('realty', 'reality', 'realities', 'really', 'realtie', 'royalty', 'realdy', 'rielty'):
            if words[i + 1]['w'].strip('.,!?').lower() != 'realty' or words[i]['w'][0] != 'N':
                fixes.append('%s %s -> North Realty' % (words[i]['w'], words[i + 1]['w']))
            words[i]['w'], words[i + 1]['w'] = _repl(words[i]['w'], 'North'), _repl(words[i + 1]['w'], 'Realty')
            i += 2
            continue
        if c in ('northrealty', 'northreality'):
            words[i]['w'] = _repl(words[i]['w'], 'North Realty')
            fixes.append('-> North Realty')
        elif c in UMESH and words[i]['w'].strip('.,!?') != 'Umesh':
            fixes.append('%s -> Umesh' % words[i]['w'])
            words[i]['w'] = _repl(words[i]['w'], 'Umesh')
        elif c in ('patil', 'pattel', 'pathel', 'pattle') and i and core(words[i - 1]['w']) == 'umesh':
            words[i]['w'] = _repl(words[i]['w'], 'Patel')
            fixes.append('-> Patel')
        elif n:
            pair = c + ' ' + n
            best = max(doubles, key=lambda d: difflib.SequenceMatcher(None, pair, d).ratio())
            if best not in COMMON_SUBURB_WORDS and difflib.SequenceMatcher(None, pair, best).ratio() >= 0.86:
                a, b = doubles[best].split(' ', 1)
                if words[i]['w'].strip('.,') + ' ' + words[i + 1]['w'].strip('.,') != doubles[best]:
                    fixes.append('%s %s -> %s' % (words[i]['w'], words[i + 1]['w'], doubles[best]))
                words[i]['w'], words[i + 1]['w'] = _repl(words[i]['w'], a), _repl(words[i + 1]['w'], b)
                i += 2
                continue
        if c in singles and c not in COMMON_SUBURB_WORDS and words[i]['w'].strip('.,!?') != singles[c]:
            words[i]['w'] = _repl(words[i]['w'], singles[c])
            fixes.append('-> ' + singles[c])
        elif len(c) >= 5 and words[i]['w'][:1].isupper() and c not in singles:
            best = max(singles, key=lambda d: difflib.SequenceMatcher(None, c, d).ratio())
            if (best not in COMMON_SUBURB_WORDS and best[0] == c[0]
                    and difflib.SequenceMatcher(None, c, best).ratio() >= 0.84):
                fixes.append('%s -> %s' % (words[i]['w'], singles[best]))
                words[i]['w'] = _repl(words[i]['w'], singles[best])
        i += 1
    return fixes


def sentences_of(words):
    sents, cur = [], []
    for k, w in enumerate(words):
        cur.append(k)
        end = re.search(r"[.?!]['\"]?$", w['w']) is not None
        gap = words[k + 1]['s'] - w['e'] if k + 1 < len(words) else 0
        if end or (gap > 0.7 and len(cur) >= 4) or len(cur) >= 40:
            sents.append(cur)
            cur = []
    if cur:
        sents.append(cur)
    return sents


def sentence_complete(words, idx):
    if not idx:
        return False
    last = words[idx[-1]]['w']
    return bool(re.search(r"[.?!]['\"]?$", last)) and core(last) not in DANGLING


def clean_takes(words):
    """v2 FIX: mark false starts, repeated takes and an unfinished last sentence as dropped.
    Returns list of (index, reason). Every real word stays."""
    n = len(words)
    keep = [True] * n
    why = {}
    toks = [re.sub(r"[^\w'%$]", '', w['w']).lower() for w in words]
    for k, w in enumerate(words):                                   # cut-off word fragments ("presen-")
        if w['w'].rstrip(',.?!').endswith('-') and len(toks[k]) <= 12:
            keep[k], why[k] = False, 'cut-off word'
    changed = True
    while changed:                                                  # immediate repeats: "you should you should"
        changed = False
        idx = [i for i in range(n) if keep[i]]
        for m in range(6, 0, -1):
            for a in range(len(idx) - 2 * m + 1):
                A = [toks[idx[a + j]] for j in range(m)]
                B = [toks[idx[a + m + j]] for j in range(m)]
                if A == B and all(A) and not (m == 1 and A[0] in REPEAT_OK):
                    gap = words[idx[a + m]]['s'] - words[idx[a + m - 1]]['e']
                    if m == 1 and gap > 0.8:
                        continue
                    for j in range(m):
                        keep[idx[a + j]], why[idx[a + j]] = False, 'repeated take'
                    changed = True
                    break
            if changed:
                break
    kept = [i for i in range(n) if keep[i]]
    sub = [words[i] for i in kept]
    sents = [[kept[j] for j in s] for s in sentences_of(sub)] if sub else []
    for si in range(len(sents) - 1):                                # restarted sentence = repeated take
        a, b = sents[si], sents[si + 1]
        ta, tb = [toks[i] for i in a], [toks[i] for i in b]
        if len(ta) < 2 or len(tb) <= len(ta):
            continue
        same = sum(1 for x, y in zip(ta, tb) if x == y) / float(len(ta))
        if (same >= 0.75 and ta[:2] == tb[:2]) or (not sentence_complete(words, a) and ta[:2] == tb[:2]):
            for i in a:
                keep[i], why[i] = False, 'repeated take'
    kept = [i for i in range(n) if keep[i]]
    sub = [words[i] for i in kept]
    sents = [[kept[j] for j in s] for s in sentences_of(sub)] if sub else []
    while len(sents) > 1 and not sentence_complete(words, sents[-1]):   # never end mid-sentence
        for i in sents[-1]:
            keep[i], why[i] = False, 'unfinished last sentence'
        sents.pop()
    return sorted(why.items())


# ------------------------------------------------------------------ audio envelope
def audio_env(wav, sr=16000, hop=0.01):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         stdout=subprocess.PIPE).stdout
    x = np.frombuffer(raw, np.float32)
    n = int(sr * hop)
    m = len(x) // n
    if m == 0:
        return np.full(1, -90.0)
    fr = x[:m * n].reshape(m, n)
    return 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-7)


# ------------------------------------------------------------------ faces
def find_model(name):
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.environ.get('NR_' + name.split('.')[0].upper(), ''), os.path.join(here, 'models', name),
              os.path.join(here, 'claude-video-effects', 'models', name),
              os.path.expanduser('~/claude-video-effects/models/' + name),
              '/home/claude/claude-video-effects/models/' + name):
        if p and os.path.exists(p):
            return p
    return None


class FaceDet:
    def __init__(self, size):
        self.size = size
        p = find_model('yunet.onnx')
        self.yn = None
        if p:
            try:
                self.yn = cv2.FaceDetectorYN.create(p, '', size, 0.7, 0.3, 50)
            except Exception:
                self.yn = None
        self.haar = None
        if self.yn is None:
            try:
                self.haar = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades,
                                                               'haarcascade_frontalface_default.xml'))
            except Exception:
                self.haar = None
        self.kind = 'YuNet' if self.yn is not None else ('Haar' if self.haar is not None else 'none')

    def detect(self, img):
        """returns best face as dict in FULL 1080x1920 coords, or None"""
        sx, sy = W / float(img.shape[1]), H / float(img.shape[0])
        if self.yn is not None:
            _, f = self.yn.detect(img)
            if f is None or len(f) == 0:
                return None
            f = max(f, key=lambda r: r[2] * r[3] * r[-1])
            if f[-1] < 0.75:
                return None
            lm = [(f[4 + 2 * k] * sx, f[5 + 2 * k] * sy) for k in range(5)]
            return dict(x=f[0] * sx, y=f[1] * sy, w=f[2] * sx, h=f[3] * sy, score=float(f[-1]), lm=lm)
        if self.haar is not None:
            g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            r = self.haar.detectMultiScale(g, 1.1, 6, minSize=(30, 30))
            if len(r) == 0:
                return None
            x, y, w, h = max(r, key=lambda q: q[2] * q[3])
            return dict(x=x * sx, y=y * sy, w=w * sx, h=h * sy, score=0.8, lm=None)
        return None


def analyse(upright, fps, dur):
    aw, ah = 540, 960
    det = FaceDet((aw, ah))
    step = max(1, int(round(float(fps) / 10)))
    rd = FrameReader(upright, (aw, ah))
    win = cv2.createHanningWindow((135, 240), cv2.CV_64F)
    samples, motion, prev_small, prev_pc = [], [], None, None
    i = 0
    while True:
        f = rd.read()
        if f is None:
            break
        small = cv2.cvtColor(cv2.resize(f, (135, 240), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        sm = small.astype(np.float32)
        motion.append(0.0 if prev_small is None else float(np.mean(np.abs(sm - prev_small))))
        prev_small = sm
        if i % step == 0:
            face = det.detect(f)
            pc = small.astype(np.float64)
            shift = 0.0
            if prev_pc is not None:
                (dx, dy), _ = cv2.phaseCorrelate(prev_pc, pc, win)
                shift = math.hypot(dx, dy) / 135.0 / (step / float(fps))   # frame-widths per second
            prev_pc = pc
            sharp = 0.0
            if face:
                x0, y0 = int(max(0, face['x'] / 2)), int(max(0, face['y'] / 2))
                x1, y1 = int(min(aw, (face['x'] + face['w']) / 2)), int(min(ah, (face['y'] + face['h']) / 2))
                if x1 - x0 > 8 and y1 - y0 > 8:
                    sharp = float(cv2.Laplacian(cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY), cv2.CV_64F).var())
            samples.append(dict(i=i, t=i / float(fps), face=face, shift=shift, sharp=sharp))
        i += 1
    rd.close()
    return samples, np.array(motion), det.kind, i


class FaceTrack:
    def __init__(self, samples):
        self.s = [(x['t'], x['face']) for x in samples]
        self.t = np.array([a for a, _ in self.s]) if self.s else np.zeros(0)

    def at(self, t, win=0.3):
        """median face box (x0,y0,x1,y1) around time t (source seconds) or None"""
        if not len(self.t):
            return None
        for wnd in (win, 0.8):
            lo, hi = np.searchsorted(self.t, t - wnd), np.searchsorted(self.t, t + wnd)
            fs = [self.s[k][1] for k in range(lo, hi) if self.s[k][1]]
            if fs:
                b = np.median([[f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h']] for f in fs], axis=0)
                return tuple(float(v) for v in b)
        return None

    def span(self, t0, t1):
        if not len(self.t):
            return []
        lo, hi = np.searchsorted(self.t, t0 - 0.05), np.searchsorted(self.t, t1 + 0.05)
        return [self.s[k][1] for k in range(lo, hi) if self.s[k][1]]


# ------------------------------------------------------------------ segmentation (person mask)
def guided(I, p, r=8, eps=2e-3):
    box = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1))
    mI, mp_ = box(I), box(p)
    a = (box(I * p) - mI * mp_) / (box(I * I) - mI * mI + eps)
    b = mp_ - a * mI
    return np.clip(box(a) * I + box(b), 0, 1)


class Segmenter:
    """mediapipe selfie segmentation (offline .tflite). Mask at 360x640, smoothed over 3 frames, feathered."""
    SW, SH = 360, 640

    def __init__(self):
        self.ok, self.kind, self.err = False, 'none', ''
        self.buf = []
        self.ts = 0
        self.flick = []
        self.last = None
        model = find_model('selfie_segmenter.tflite')
        try:
            import mediapipe as mp
            from mediapipe.tasks.python import vision
            from mediapipe.tasks.python.core.base_options import BaseOptions
            if not model:
                raise RuntimeError('selfie_segmenter.tflite not found')
            self.mp = mp
            self.seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
                base_options=BaseOptions(model_asset_path=model), running_mode=vision.RunningMode.VIDEO,
                output_confidence_masks=True, output_category_mask=False))
            self.ok, self.kind = True, 'mediapipe selfie segmenter'
        except Exception as e:
            self.err = str(e)[:120]

    def reset(self):
        self.buf = []
        self.last = None

    def close(self):
        try:
            if self.ok:
                self.seg.close()
                self.ok = False
        except Exception:
            pass

    def __call__(self, bgr):
        small = cv2.resize(bgr, (self.SW, self.SH), interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        self.ts += 40
        img = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb))
        ms = self.seg.segment_for_video(img, self.ts).confidence_masks
        m = ms[-1].numpy_view().astype(np.float32)
        m = m.reshape(m.shape[0], m.shape[1])
        if m.shape[:2] != (self.SH, self.SW):
            m = cv2.resize(m, (self.SW, self.SH), interpolation=cv2.INTER_LINEAR)
        m = guided(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, m)
        m = np.clip((m - 0.5) * 1.8 + 0.5, 0, 1)
        self.buf = (self.buf + [m])[-3:]                              # smooth over 3 frames
        sm = np.mean(self.buf, axis=0) if len(self.buf) > 1 else m
        sm = cv2.GaussianBlur(sm, (0, 0), 1.6)                        # feathered edge
        if self.last is not None:
            self.flick.append(float(np.mean(np.abs(sm - self.last))))
        self.last = sm
        return sm


def mask_full(m):
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)


# ------------------------------------------------------------------ 3. classify
def classify(words, samples, dur):
    speech = 0.0
    if words:
        iv = sorted((w['s'], w['e']) for w in words)
        a, b = iv[0]
        for s, e in iv[1:]:
            if s - b < 0.35:
                b = max(b, e)
            else:
                speech += b - a
                a, b = s, e
        speech += b - a
    speech_ratio = speech / max(dur, 0.1)
    faces = [s['face'] for s in samples if s['face']]
    face_ratio = len(faces) / float(max(1, len(samples)))
    face_h = float(np.median([f['h'] / H for f in faces])) if faces else 0.0
    shifts = [s['shift'] for s in samples[1:]]
    cam = float(np.median(shifts)) if shifts else 0.0
    cam90 = float(np.percentile(shifts, 90)) if shifts else 0.0
    jit = 0.0
    if len(faces) > 3:
        c = np.array([[f['x'] + f['w'] / 2, f['y'] + f['h'] / 2] for f in faces])
        jit = float(np.median(np.abs(np.diff(c, axis=0)).sum(1)) / max(1, np.median([f['h'] for f in faces])))
    nofacerun, run_ = 0.0, 0.0
    dt = (samples[1]['t'] - samples[0]['t']) if len(samples) > 1 else 0.1
    for s in samples:
        run_ = run_ + dt if not s['face'] else 0.0
        nofacerun = max(nofacerun, run_)
    m = dict(speech_ratio=round(speech_ratio, 2), face_ratio=round(face_ratio, 2), face_height=round(face_h, 3),
             camera_motion=round(cam, 3), camera_motion_p90=round(cam90, 3), face_jitter=round(jit, 3),
             longest_no_face_s=round(nofacerun, 1))
    if speech_ratio >= 0.3 and face_ratio >= 0.6 and nofacerun < 2.0:
        if face_h >= 0.28 or (cam >= 0.06 and jit >= 0.08):
            t, why = 'SELFIE', 'speech + face present; face very large or handheld movement'
        else:
            t, why = 'TALKING_HEAD', 'speech + steady face most of the time'
    elif speech_ratio >= 0.3:
        t, why = 'MIXED', 'speech, but face missing for long stretches (property shots)'
    elif face_ratio < 0.5 or cam >= 0.03:
        t, why = 'WALKTHROUGH', 'little speech, moving camera / no presenter'
    else:
        t, why = ('MIXED' if speech_ratio >= 0.12 else 'WALKTHROUGH'), 'little speech'
    return t, why, m


# ------------------------------------------------------------------ 4. cut
class Timeline:
    def __init__(self, segs, fps):
        self.segs, self.fps = segs, float(fps)
        self.offs, o = [], 0
        for fa, fb in segs:
            self.offs.append(o)
            o += fb - fa
        self.nout = o

    @property
    def dur(self):
        return self.nout / self.fps

    def s2o(self, t):
        f = t * self.fps
        for (fa, fb), off in zip(self.segs, self.offs):
            if f < fa:
                return off / self.fps
            if f <= fb:
                return (off + f - fa) / self.fps
        return self.dur

    def o2s(self, t):
        f = t * self.fps
        for (fa, fb), off in zip(self.segs, self.offs):
            if f < off + (fb - fa):
                return (fa + max(0.0, f - off)) / self.fps
        return self.segs[-1][1] / self.fps if self.segs else 0.0

    def cut_points(self):
        return [o / self.fps for o in self.offs[1:]]


def refine_words(words, env, hop=0.01):
    """Make word edges follow the audio. Whisper often stretches a word over the silence next to it;
    silence is trimmed off the word (it is a pause, not part of the word), sound is never trimmed."""
    if not words:
        return 0.0
    n = len(env)
    sm = np.array([np.median(env[max(0, k - 2):k + 3]) for k in range(n)]) if n > 5 else env
    noise = float(np.percentile(sm, 20))
    vals = [sm[int(w['s'] / hop):max(int(w['s'] / hop) + 1, int(w['e'] / hop))] for w in words]
    speech_lvl = float(np.median(np.concatenate([v for v in vals if len(v)])))
    thr = max(noise + 10.0, speech_lvl - 14.0)
    snd_thr = noise + 7.0
    deep_thr = noise + 4.0
    snd = lambda k: 0 <= k < n and sm[k] > snd_thr
    deep = lambda k: 0 <= k < n and sm[k] < deep_thr
    for w in words:
        s, e = w['s'], w['e']
        for _ in range(3):
            a, b = int(round(s / hop)), int(round(e / hop))
            best, k = None, a
            while k < b:
                if deep(k):
                    j = k
                    while j < b and deep(j):
                        j += 1
                    if (j - k) * hop >= 0.2 and (best is None or j - k > best[1] - best[0]):
                        best = (k, j)
                    k = j
                else:
                    k += 1
            if best is None:
                break
            before = sum(1 for q in range(a, best[0]) if snd(q))
            after = sum(1 for q in range(best[1], b) if snd(q))
            if before <= after:
                s = best[1] * hop - 0.02
            else:
                e = best[0] * hop + 0.02
            if e - s < 0.06:
                s, e = w['s'], w['e']
                break
        a, b = int(round(s / hop)), int(round(e / hop))
        j = a
        while j < b - 4 and not snd(j):
            j += 1
        s = max(s, j * hop - 0.02)
        j = b - 1
        while j > int(s / hop) + 4 and not snd(j):
            j -= 1
        e = min(e, (j + 1) * hop + 0.02)
        w['rs'], w['re'] = s, max(e, s + 0.04)
    for k, w in enumerate(words):
        lo = words[k - 1]['re'] if k else 0.0
        hi = words[k + 1]['rs'] if k + 1 < len(words) else n * hop
        j = int(w['rs'] / hop) - 1
        while j * hop > max(lo, w['rs'] - 0.25) and snd(j):
            j -= 1
        w['rs'] = max(lo, min(w['rs'], (j + 1) * hop))
        j = int(w['re'] / hop)
        while j * hop < min(hi, w['re'] + 0.25) and snd(j):
            j += 1
        w['re'] = min(max(w['re'], j * hop), max(hi, w['re']))
    for k in range(1, len(words)):
        if words[k]['rs'] < words[k - 1]['re']:
            m = (words[k]['rs'] + words[k - 1]['re']) / 2
            words[k]['rs'] = words[k - 1]['re'] = m
    return thr


def quiet_runs(env, a, b, thr, hop=0.01):
    ka, kb = int(math.ceil(a / hop)), int(b / hop)
    if kb <= ka:
        return [(a, b)]
    loud = env[ka:kb] > thr
    runs, k = [], 0
    while k < len(loud):
        if loud[k]:
            j = k
            while j < len(loud) and loud[j]:
                j += 1
            if (j - k) * hop >= 0.12:
                runs.append(((ka + k) * hop, (ka + j) * hop))
            k = j
        else:
            k += 1
    out, cur = [], a
    for s, e in runs:
        out.append((cur, s))
        cur = e
    out.append((cur, b))
    return [(x, y) for x, y in out if y > x]


def plan_cuts_speech(words, env, thr, dur, ctype, track, dropped=()):
    """words = KEPT words only; dropped = removed words (false starts etc.) - their audio is cut out."""
    removed = []
    dropped = sorted(dropped, key=lambda w: w['rs'])
    has_drop = lambda a, b: any(a - 1e-3 <= d['rs'] and d['re'] <= b + 1e-3 for d in dropped)
    for k in range(len(words) - 1):
        a, b = words[k]['re'], words[k + 1]['rs']
        if has_drop(a, b):
            removed.append((a + PAD, b - PAD_IN))
            continue
        if b - a <= MIN_PAUSE:
            continue
        if ctype == 'MIXED' and b - a > 1.5 and not track.span(a, b):
            mid = (a + b) / 2
            keep = min(2.5, b - a - 2 * PAD)
            if mid - keep / 2 - (a + PAD) > 0.02:
                removed.append((a + PAD, mid - keep / 2))
            if (b - PAD) - (mid + keep / 2) > 0.02:
                removed.append((mid + keep / 2, b - PAD))
            continue
        if WORD_PAUSES:                                   # v8f: every gap between words > 0.25 s goes
            removed.append((a + PAD, b - PAD_IN))
            continue
        for x, y in quiet_runs(env, a, b, thr):
            if y - x > MIN_PAUSE:
                removed.append((x + PAD, y - PAD))
    lead = PAD
    if ctype == 'MIXED' and words[0]['rs'] > 1.5 and not track.span(0, words[0]['rs']):
        lead = min(2.5, words[0]['rs'])
    first_drop = [d['re'] for d in dropped if d['re'] <= words[0]['rs']]
    start = max(0.0, words[0]['rs'] - lead, (max(first_drop) + 0.02) if first_drop else 0.0)
    start = min(start, max(0.0, words[0]['rs'] - 0.01))              # v8g: never inside his first word
    tail = 0.12
    if ctype == 'MIXED' and dur - words[-1]['re'] > 1.5 and not track.span(words[-1]['re'], dur):
        tail = 2.5
    end = min(dur, words[-1]['re'] + tail)
    after = [d['rs'] for d in dropped if d['rs'] >= words[-1]['re']]
    if after:
        end = min(end, max(words[-1]['re'] + 0.02, min(after) - 0.03))
    return start, end, removed


def plan_cuts_walkthrough(motion, fps, words, dur):
    fps = float(fps)
    m = np.convolve(motion, np.ones(5) / 5, mode='same') if len(motion) > 5 else motion
    med = float(np.median(m)) if len(m) else 0
    in_word = lambda t: any(w['s'] - 0.05 <= t <= w['e'] + 0.05 for w in words)
    scenes, last = [0.0], 0.0
    for k, v in enumerate(motion):
        t = k / fps
        if v > max(12.0, 5 * med) and t - last > 1.0:
            scenes.append(t)
            last = t
    scenes.append(dur)
    removed = []
    for s0, s1 in zip(scenes[:-1], scenes[1:]):
        t = s0
        while s1 - t > 4.0:
            lo, hi = int((t + 2.5) * fps), int(min(t + 4.0, s1) * fps)
            if hi <= lo:
                break
            c = (lo + int(np.argmax(m[lo:hi]))) / fps if hi > lo else (t + 3.2)
            while in_word(c) and c < s1:
                c += 0.05
            skip = 0.8 if (s1 - c) > 3.3 else 0.0
            if skip and not any(in_word(c + q * 0.1) for q in range(9)):
                removed.append((c, c + skip))
                t = c + skip
            else:
                t = c
        if s1 - s0 < 1.0 and not any(in_word(s0 + q * 0.1) for q in range(int((s1 - s0) * 10))):
            removed.append((s0, s1))
    return 0.0, dur, removed


def to_segments(start, end, removed, fps):
    fps = float(fps)
    removed = sorted((a, b) for a, b in removed if b - a > 1.0 / fps)
    keep, cur = [], start
    for a, b in removed:
        if a > cur:
            keep.append((cur, a))
        cur = max(cur, b)
    if end > cur:
        keep.append((cur, end))
    segs = []
    for a, b in keep:
        fa, fb = int(round(a * fps)), int(round(b * fps))
        if fb - fa < 1:
            continue
        if segs and fa - segs[-1][1] <= 1:
            segs[-1] = (segs[-1][0], fb)
        else:
            segs.append((fa, fb))
    return segs


# ------------------------------------------------------------------ 5-8. plan the edit
class Plan:
    pass


def levels_of(P):
    """v8g: zoom levels from the clip's own framing - a big face (>= 28 % of the height, selfie framing) gets the
    gentle SELFIE punch-ins whatever the type (a MIXED clip filmed as a selfie must not be pushed to 128 %)."""
    if P.ctype != 'WALKTHROUGH' and getattr(P, 'face_h', 0) >= 0.28:
        return LEVELS['SELFIE']
    return LEVELS[P.ctype]


def make_zones(P):
    lv = levels_of(P)
    tl, words = P.tl, P.words
    if not words or P.ctype == 'WALKTHROUGH':
        return [dict(t0=0.0, t1=tl.dur, level='WIDE', z=1.0)]
    cuts = tl.cut_points()
    bounds = [0.0]
    for si in P.sents[1:]:
        w0 = words[si[0]]
        prev_end = words[si[0] - 1]['eo']
        cand = [c for c in cuts if prev_end - 0.02 <= c <= w0['so'] + 0.02]
        b = min(cand, key=lambda c: abs(c - w0['so'])) if cand else max(prev_end, w0['so'] - 0.06)
        bounds.append(b)
    bounds.append(tl.dur)
    zones = []
    for k in range(len(P.sents)):
        t0, t1 = bounds[k], bounds[k + 1]
        if t1 - t0 < 0.05:
            continue
        level = 'KEY' if k == P.key_sent else ('TIGHT' if k % 2 == 1 else 'WIDE')
        pieces = [(t0, t1)]
        while pieces[-1][1] - pieces[-1][0] > 5.0:
            a, b = pieces.pop()
            target = a + min(3.5, (b - a) / 2)
            opts = [c for c in cuts if a + 1.5 < c < b - 1.5] + \
                   [words[j]['so'] - 0.03 for j in P.sents[k] if a + 1.5 < words[j]['so'] < b - 1.5]
            c = min(opts, key=lambda c: abs(c - target)) if opts else target
            pieces += [(a, c), (c, b)]
        for j, (a, b) in enumerate(pieces):
            L = level if j == 0 else ('WIDE' if zones and zones[-1]['level'] != 'WIDE' else 'TIGHT')
            zones.append(dict(t0=a, t1=b, level=L, z=lv[L]))
    if zones:
        z0 = zones[0]
        if z0['t1'] > 1.5 + 0.4:
            zones.insert(1, dict(t0=1.5, t1=z0['t1'], level='WIDE', z=lv['WIDE']))
            z0['t1'] = 1.5
        z0['level'], z0['z'] = 'FIRST', lv['FIRST']
        if len(zones) > 1 and zones[1]['level'] in ('TIGHT', 'FIRST') and zones[1]['level'] != 'KEY':
            zones[1]['level'], zones[1]['z'] = 'WIDE', lv['WIDE']
    out = []
    for z in zones:
        if out and abs(out[-1]['z'] - z['z']) < 1e-3:
            out[-1]['t1'] = z['t1']
        else:
            out.append(z)
    return out


def split_zones(P, t):
    lv = levels_of(P)
    for k, z in enumerate(P.zones):
        if z['t0'] + 0.5 < t < z['t1'] - 0.5:
            nl = 'WIDE' if z['level'] != 'WIDE' else 'TIGHT'
            nxt = P.zones[k + 1] if k + 1 < len(P.zones) else None
            if nxt is not None and abs(nxt['z'] - lv[nl]) < 1e-3:
                return False
            P.zones.insert(k + 1, dict(t0=t, t1=z['t1'], level=nl, z=lv[nl]))
            z['t1'] = t
            return True
    return False


def zone_at(P, t):
    for z in P.zones:
        if z['t0'] - 1e-6 <= t < z['t1']:
            return z
    return P.zones[-1]


def head_top(f):
    return f[1] - 0.35 * (f[3] - f[1])


def zone_crop(P, z):
    """crop window for a zone: horizontally centred on the face, vertical headroom shift applied.
    Also sets the motion anchor (centre of the top of the head) so push-ins never move the head top."""
    zz = z['z']
    cw, ch = W / zz, H / zz
    if z.get('face'):
        fx = (z['face'][0] + z['face'][2]) / 2
        fy = (z['face'][1] + z['face'][3]) / 2
    else:
        fx, fy = W / 2, H / 2
    x0 = clamp(fx - cw / 2, 0, W - cw)
    y0 = clamp(fy - max(fy, 0.28 * H) / zz, 0, H - ch)
    if getattr(P, 'gfx_top', False):                    # v8b: zoom from the top edge -> his face moves down
        y0 = 0.0
    y0 -= z.get('shift', 0.0) / zz
    z['x0'], z['y0'] = x0, y0
    if z.get('face'):
        f = z['face']
        z['anchor'] = (((f[0] + f[2]) / 2 - x0) * zz, clamp((head_top(f) - y0) * zz, 0, H))
    else:
        z['anchor'] = (W / 2, H / 2)
    return x0, y0


def refresh_crops(P):
    for z in P.zones:
        mid0, mid1 = P.tl.o2s(z['t0']), P.tl.o2s(max(z['t0'], z['t1'] - 1e-3))
        fs = P.track.span(mid0, mid1)
        z['face'] = (tuple(np.median([[f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h']] for f in fs], axis=0))
                     if fs else None)
        if z['face'] is None and z['z'] > 1.0:
            z['z'], z['level'] = 1.0, 'WIDE'
        rz = reframe_zoom(P, fs)                          # v8h: face at the frame edge -> a little zoom moves it
        if rz > z['z'] + 1e-3:                            # 5 % inside (only if the filmed frame allows it)
            z['z'], z['reframe'] = rz, True
        z['edge'] = bool(fs) and any(f['x'] < 0.06 * W or f['x'] + f['w'] > 0.94 * W for f in fs)
        zone_crop(P, z)


REFRAME_MAX, REFRAME_MARGIN = 1.15, 0.06


def reframe_zoom(P, fs):
    """v8h: zoom needed so his face sits >= 5 % (6 % with the push-in) inside the left / right edge. 1.0 when the
    face is well inside, or when the phone itself cut the face (nothing to gain) or it would need > 115 %."""
    if not fs or P.ctype == 'WALKTHROUGH':
        return 1.0
    x0s = [f['x'] for f in fs]
    x1s = [f['x'] + f['w'] for f in fs]
    a, b = float(np.percentile(x0s, 10)), float(np.percentile(x1s, 90))
    if a < 2 or b > W - 2:
        return 1.0
    m = REFRAME_MARGIN * W
    zz = max(m / a if a < m else 1.0, m / (W - b) if b > W - m else 1.0)
    if (b - a) * zz > (1 - 2 * REFRAME_MARGIN) * W:
        return 1.0
    return zz if zz <= REFRAME_MAX else 1.0


# ---- motion
def kh_zoom(f):
    """v7 kinetic hook: extra zoom at output frame f (115 % -> 100 %, ease-out over KH_F frames)."""
    if f < 0 or f >= KH_F:
        return 1.0
    return 1.0 + KH_ZOOM * (1 - ease_out(f / float(KH_F)))


def motion_scale(P, t, z=None):
    kz = kh_zoom(int(round(t * float(P.fps)))) if getattr(P, 'kh_on', False) else 1.0
    if not P.opt.motion:
        return kz
    return kz * _motion_scale(P, t, z)


def _motion_scale(P, t, z=None):
    z = z or zone_at(P, t)
    if z.get('edge'):                                     # v8h: face near the frame edge - no push-in / punch
        return 1.0                                        # (it would push his face out of the frame)
    d = max(1e-3, z['t1'] - z['t0'])
    s = 1.0 + PUSH * ease_io((t - z['t0']) / d)
    fpsf = float(P.fps)
    pk = 0.0
    for tp in P.punches:
        f = (t - tp) * fpsf
        if 0 <= f < 3:
            pk = max(pk, PUNCH * ease_out(f / 3.0))
        elif 3 <= f < 9:
            pk = max(pk, PUNCH * (1 - ease_io((f - 3) / 6.0)))
    return s * (1 + pk)


def compose(A, B):
    M = np.zeros((2, 3))
    M[:, :2] = A[:, :2] @ B[:, :2]
    M[:, 2] = A[:, :2] @ B[:, 2] + A[:, 2]
    return M


def photo_at(P, t):
    for v in P.visuals:
        if v.get('photo') and v['t0'] <= t < v['t1']:
            return v
    return None


def _hook_ease(P, t):
    """(previous zone, weight of the NEW framing) while the reframing at the end of the hook glides, else None."""
    if not getattr(P, 'hook_on', False):
        return None
    d = HOOK_EASE / float(P.fps)
    if not (P.hook_t1 - 1e-6 <= t < P.hook_t1 + d):
        return None
    k = next((i for i, z in enumerate(P.zones) if abs(z['t0'] - P.hook_t1) < 1e-3), None)
    if not k:
        return None
    return P.zones[k - 1], ease_io((t - P.hook_t1) / d)


def xforms(P, t):
    """(Mbase, Mphoto|None): source(upright) -> output for the frame; Mphoto moves the person layer
    (Umesh scaled to 80% and moved down) while a property photo is on screen."""
    Mb, Mp = _xforms(P, t)
    he = _hook_ease(P, t)
    if he is not None and he[1] < 1:
        Mo, _ = _xforms(P, t, he[0])
        Mb = Mo * (1 - he[1]) + Mb * he[1]
    return Mb, Mp


def _xforms(P, t, z=None):
    z = z or zone_at(P, t)
    zz = z['z']
    Mz = np.array([[zz, 0, -z['x0'] * zz], [0, zz, -z['y0'] * zz]], float)
    s = motion_scale(P, t, z)
    ax, ay = z['anchor']
    Mm = np.array([[s, 0, ax * (1 - s)], [0, s, ay * (1 - s)]], float)
    Mb = compose(Mm, Mz)
    Mp = None
    v = photo_at(P, t)
    if v is not None:
        dy = v['person_dy']
        Mp = np.array([[0.8, 0, ax * 0.2], [0, 0.8, ay * 0.2 + dy]], float)
    return Mb, Mp


def face_out(P, t_out, raw=False):
    b = P.track.at(P.tl.o2s(min(t_out, P.tl.dur - 1e-3)))
    if b is None:
        return None
    Mb, Mp = xforms(P, t_out)
    M = compose(Mp, Mb) if Mp is not None else Mb
    if not raw and getattr(P, 'gfx_ready', False):                 # v8: moved down / shrunk / under the plan
        if plan_cover(P, t_out) > 0.99:
            return None
        G = gfx_matrix(P, t_out)
        if G is not None:
            M = compose(G, M)
    x0, y0 = M[0, 0] * b[0] + M[0, 2], M[1, 1] * b[1] + M[1, 2]
    x1, y1 = M[0, 0] * b[2] + M[0, 2], M[1, 1] * b[3] + M[1, 2]
    return (x0, y0, x1, y1)


def faces_out(P, t0, t1, step=0.04):
    out, t = [], t0
    while t <= t1 + 1e-6:
        f = face_out(P, t)
        if f:
            out.append((t, f))
        t += step
    return out


# ---- hook
def hook_clause(P):
    if not P.words or not P.sents:
        return None, False
    toks = [P.words[k]['w'] for k in P.sents[0]]
    clause = []
    for t in toks:
        clause.append(t)
        if re.search(r"[,;:]$", t) and len(clause) >= 3:
            break
    clean = [re.sub(r"[^\w'%$-]", '', t) for t in clause]
    clean = [c for c in clean if c]
    q = bool(re.match(r"(thinking|want|wanting|looking|planning|are you|do you|is |should|how|what|why|can|will|ready)",
                      ' '.join(clean).lower())) or toks[len(clause) - 1].endswith('?')
    return clean, q


def make_hook_text(P):
    """v1 hook (box style): up to 6 words of the first clause."""
    if getattr(P, 'hook_words', None):                                  # v8
        return ' '.join(P.hook_words).upper()
    clean, q = hook_clause(P)
    if not clean:
        return None
    clean = list(clean)
    while clean and clean[0].lower() in FILLERS and len(clean) > 3:
        clean.pop(0)
    if len(clean) > 6:
        clean = clean[:6]
        while len(clean) > 3 and clean[-1].lower() in STOPS:
            clean.pop()
    txt = ' '.join(clean).upper()
    return txt + ('?' if q and not txt.endswith('?') else '')


def hb_fit(words):
    """best 2-line split of words for the text-behind-head title -> (lines, em) or None."""
    best = None
    maxw = 0.92 * W
    cands = [[' '.join(words)]] if len(words) == 1 else []
    for k in range(1, len(words)):
        cands.append([' '.join(words[:k]), ' '.join(words[k:])])
    for lines in cands:
        em = min(HB_MAX, min(maxw / max(1.0, tw('blk', l, 100) / 100.0) for l in lines))
        if best is None or em > best[1]:
            best = (lines, em)
    return best


def make_hook_behind_text(P):
    """BIG 2-line hook from his first clause, lead-ins dropped so it fits at ~140-160 px."""
    if getattr(P, 'hook_words', None):                                  # v8: hook text from the graphics plan
        fit = hb_fit([w.upper() for w in P.hook_words])
        if fit:
            return dict(lines=fit[0], em=min(fit[1], HB_MAX), text=' '.join(fit[0]))
    clean, q = hook_clause(P)
    if not clean:
        return None
    ws = [c for c in clean]
    low = ' '.join(ws).lower()
    for li in LEAD_INS:
        if low.startswith(li + ' ') and len(ws) - len(li.split()) >= 2:
            ws = ws[len(li.split()):]
            break
    while ws and ws[0].lower() in FILLERS and len(ws) > 2:
        ws.pop(0)
    tries = []
    for a in range(0, len(ws)):
        for b in range(len(ws), a, -1):
            sub = ws[a:b]
            if len(sub) < 2 and len(ws) >= 2:
                continue
            if sub[-1].lower() in STOPS or sub[0].lower() in ('and', 'or', 'to', 'of'):
                continue
            txt = [s.upper() for s in sub]
            if q:
                txt[-1] = txt[-1].rstrip('?') + '?'
            fit = hb_fit(txt)
            if fit and fit[1] >= HB_MIN:
                tries.append((len(sub), -a, fit))
    if not tries:
        return None
    tries.sort(key=lambda x: (x[0], x[1], x[2][1]), reverse=True)
    lines, em = tries[0][2]
    return dict(lines=lines, em=em, text=' '.join(lines))


def build_hook_behind(P, hb):
    em = int(hb['em'])
    sprs = []
    ch = cap_h('blk', em)
    gap = 0.20 * em
    for ln in hb['lines']:
        spr, inf = text_sprite([(ln, WHITE)], 'blk', em, shadow=(0, 6, 16, 0.85, NAVY))
        sprs.append((spr, inf))
    hb['sprites'] = sprs
    hb['cap'] = ch
    hb['gap'] = gap
    hb['block_h'] = len(sprs) * ch + (len(sprs) - 1) * gap
    hb['width'] = max(i['text_w'] for _, i in sprs)
    hb['words'] = []                                   # v7: one sprite per word for the kinetic hook
    f = font('blk', em)
    for li, ln in enumerate(hb['lines']):
        toks = ln.split(' ')
        for k, tok in enumerate(toks):
            xl = f.getlength(' '.join(toks[:k]) + (' ' if k else ''))
            spr, inf = text_sprite([(tok, WHITE)], 'blk', em, shadow=(0, 6, 16, 0.85, NAVY))
            n = len(hb['words'])
            start = -KH_WORD_F if n == 0 else 1 + (n - 1) * KH_STEP     # word 1 already landed on frame 0
            hb['words'].append(dict(line=li, xl=xl, w=f.getlength(tok), spr=spr, inf=inf, start=start, text=tok))
    hb['landed_f'] = hb['words'][-1]['start'] + KH_WORD_F
    return hb


def word_pop(fr_):
    """kinetic hook word scale/alpha at frames since its start: 60 -> 105 -> 100 %."""
    if fr_ < 0:
        return 0.0, 0.0
    if fr_ < 3:
        return 0.60 + 0.45 * ease_out((fr_ + 1) / 3.0), (0.55 if fr_ < 1 else 1.0)
    if fr_ < KH_WORD_F:
        return 1.05 - 0.05 * ease_io((fr_ - 2) / float(KH_WORD_F - 2)), 1.0
    return 1.0, 1.0


def draw_hook_words(P, img, fi, bl, a_in):
    hb = P.hb
    for wd in hb['words']:
        s, a = word_pop(fi - wd['start'])
        if getattr(P, 'hook_cover', False):              # v8i: frame 0 is the Instagram cover - whole hook at once
            s, a = 1.0, 1.0
        if a <= 0:
            continue
        lspr, linf = hb['sprites'][wd['line']]
        lx, ly = hb['pos'][wd['line']]
        X, Y = lx + linf['cap_x0'], ly + linf['cap_y0']
        wc, yc = X + wd['xl'] + wd['w'] / 2.0, Y + hb['cap'] / 2.0
        spr, inf = wd['spr'], wd['inf']
        h, w = spr.shape[:2]
        ox, oy = w / 2.0 - inf['cap_x0'] - inf['text_w'] / 2.0, h / 2.0 - inf['cap_y0'] - inf['cap_h'] / 2.0
        if fi - wd['start'] < 3 and not getattr(P, 'hook_cover', False):   # faint leading ghost (off for v8i)
            g = s * 1.07
            bl.blit_scaled(img, spr, wc + ox * g, yc + oy * g, g, 0.28 * a * a_in, 'hook')
        bl.blit_scaled(img, spr, wc + ox * s, yc + oy * s, s, a * a_in, 'hook')


def place_hook_behind(hb, top):
    hb['top'] = top
    hb['pos'] = []
    y = top
    for spr, inf in hb['sprites']:
        hb['pos'].append((W / 2 - inf['cap_x0'] - inf['text_w'] / 2, y - inf['cap_y0']))
        y += hb['cap'] + hb['gap']
    hb['rect'] = (W / 2 - hb['width'] / 2, top, W / 2 + hb['width'] / 2, top + hb['block_h'])


def layout_hook_box(P, text):
    """v1 fallback hook: Navy box with white title + orange underline in the 10-19% band."""
    maxw = 0.86 * W
    words = text.split()
    options = [[text]]
    if len(words) >= 3:
        cut = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:]))))
        options.append([' '.join(words[:cut]), ' '.join(words[cut:])])
    best = None
    for lines in options:
        for em in range(92, 52, -3):
            wmax = max(tw('blk', l, em) for l in lines)
            if wmax > maxw - 2 * 34:
                continue
            ch = cap_h('blk', em)
            lead = 0.30 * em
            hbox = 22 + len(lines) * ch + (len(lines) - 1) * lead + 12 + 6 + 20
            if TOP0 + hbox <= TOP1 + 1:
                if best is None or em > best['em'] * 1.05:
                    best = dict(lines=lines, em=em, w=wmax + 68, h=hbox, ch=ch, lead=lead)
                break
    if best is None:
        return None
    x0 = W / 2 - best['w'] / 2
    best['rect'] = (x0, TOP0, x0 + best['w'], TOP0 + best['h'])
    img = Image.new('RGBA', (int(best['w']) + 2, int(best['h']) + 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, best['w'], best['h']], 16, fill=NAVY + (247,))
    y = 22
    for ln in best['lines']:
        d.text((best['w'] / 2, y + best['ch']), ln, font=font('blk', best['em']), fill=WHITE, anchor='ms')
        y += best['ch'] + best['lead']
    y = y - best['lead'] + 12
    uw = min(wmax, best['w'] - 40)
    d.rounded_rectangle([best['w'] / 2 - uw / 2, y, best['w'] / 2 + uw / 2, y + 6], 3, fill=ORANGE)
    best['sprite'] = pil_to_pm(img)
    best['text'] = text
    return best


# ---- numbers (v1) and spoken visuals
def words2num(toks):
    total, cur, seen = 0, 0, False
    for t in toks:
        if t in NUMW:
            cur += NUMW[t]
            seen = True
        elif t == 'hundred':
            cur = max(cur, 1) * 100
            seen = True
        elif t in SCALEW:
            total += max(cur, 1) * SCALEW[t]
            cur = 0
            seen = True
        elif t == 'and':
            continue
        else:
            return None
    return total + cur if seen else None


def find_numbers(P):
    """v1 key-graphic number finder: money, %, numbers with units."""
    words = P.words
    toks = [core(w['w']) for w in words]
    sent_of = {}
    for si, s in enumerate(P.sents):
        for k in s:
            sent_of[k] = si
    sent_text = [' '.join(toks[k] for k in s) for s in P.sents]
    cands = []
    numish = lambda t: bool(re.search(r'\d', t)) or t in NUMW or t in SCALEW or t in ('$', '%', 'percent', 'dollars')
    k = 0
    while k < len(words):
        t = toks[k]
        if numish(t) and t not in ('and',):
            j = k
            while j + 1 < len(words) and (numish(toks[j + 1]) or (toks[j + 1] in ('and', 'point', 'per', 'cent')
                                                                  and j + 2 < len(words) and numish(toks[j + 2]))
                                          or toks[j + 1] in ('percent', 'dollars', 'cent')):
                j += 1
            run_ = toks[k:j + 1]
            raw = [words[q]['w'].strip(',.;:!?') for q in range(k, j + 1)]
            money = any('$' in r for r in raw) or 'dollars' in run_
            pct = any('%' in r for r in raw) or 'percent' in run_ or 'cent' in run_
            digits = any(re.search(r'\d', r) for r in raw)
            unit = toks[j + 1] if j + 1 < len(words) and toks[j + 1] in UNITS else None
            val = None
            if digits:
                txt = ' '.join(r for r in raw if r.lower() not in ('dollars', 'percent', 'per', 'cent'))
                try:
                    num = float(re.sub(r'[^\d.]', '', txt) or 'x')
                    mult = 1000 if any(r in SCALEW for r in run_) else 1
                    val = num * (SCALEW.get(next((r for r in run_ if r in SCALEW), ''), 1) if mult > 1 else 1)
                except ValueError:
                    val = None
                if pct and '%' not in txt:
                    txt += '%'
                if money and '$' not in txt:
                    txt = '$' + txt
            else:
                val = words2num([r for r in run_ if r not in ('dollars', 'percent', 'per', 'cent')])
                txt = None
                if val is not None:
                    txt = '{:,}'.format(val)
                    if money:
                        txt = '$' + txt
                    if pct:
                        txt += '%'
            ok = txt and (digits or money or pct or unit or (val is not None and val >= 10))
            if ok:
                st = sent_text[sent_of.get(k, 0)] if P.sents else ''
                if not money and val is not None and val >= 50000 and not unit:
                    money = True                                  # "650 thousand" in property talk = a price
                cands.append(dict(k0=k, k1=j, txt=txt, val=val, money=money, pct=pct, unit=unit,
                                  sold='sold' in st.split()))
            k = j + 1
            continue
        k += 1
    return cands


def compact_money(v, txt):
    if v is None:
        return txt.upper()
    if v >= 10 ** 6:
        s = ('%.2f' % (v / 1e6)).rstrip('0').rstrip('.')
        return '$%sM' % s
    if v >= 10000:
        return '$%dK' % int(round(v / 1000.0))
    return '${:,}'.format(int(v))


def visual_candidates(P):
    words = P.words
    toks = [core(w['w']).replace("'", '') for w in words]
    st = [stem(t) for t in toks]
    cands, used = [], set()
    nums = find_numbers(P)
    for n in nums:
        if n['money'] or n['pct']:
            lab = 'SOLD' if n['sold'] else ('PRICE' if n['money'] else 'RATE')
            big = compact_money(n['val'], n['txt']) if n['money'] else n['txt'].upper()
            cands.append(dict(k0=n['k0'], k1=n['k1'], icon='dollar' if n['money'] else 'percent', label=big + ' ' + lab,
                              number=big, prio=0, word=' '.join(words[q]['w'] for q in range(n['k0'], n['k1'] + 1))))
            used.update(range(n['k0'], n['k1'] + 1))
    for s in SUBURBS:                                                # suburb -> map pin
        parts = s.lower().split()
        for k in range(len(words)):
            if toks[k:k + len(parts)] == parts and s.lower() not in COMMON_SUBURB_WORDS and k not in used:
                cands.append(dict(k0=k, k1=k + len(parts) - 1, icon='pin', label=s.upper(), number=None, prio=1,
                                  word=s))
                used.update(range(k, k + len(parts)))
    phrases = []
    for ph_list, icon, label, prio in VISUAL_MAP:
        for ph in ph_list:
            phrases.append(([stem(p) for p in ph.split()], icon, label, prio))
    phrases.sort(key=lambda x: -len(x[0]))
    k = 0
    while k < len(words):
        if k in used:
            k += 1
            continue
        hit = None
        for parts, icon, label, prio in phrases:
            L = len(parts)
            if st[k:k + L] == parts:
                hit = (parts, icon, label, prio)
                break
        if hit is None:
            k += 1
            continue
        parts, icon, label, prio = hit
        L = len(parts)
        if icon == 'park' and k and re.search(r'car$', toks[k - 1]):      # v8g: "two-car park" is parking
            icon, label = 'car', 'CAR PARK'
        if icon.startswith('badge'):                     # "First," / "Second" only when it starts a point
            raw = words[k]['w']
            lead = k == 0 or re.search(r'[.?!,:]$', words[k - 1]['w']) or re.search(r'[,:]$', raw)
            if not lead:
                k += 1
                continue
        num = None
        if k > 0 and (k - 1) not in used:
            pt = toks[k - 1]
            if re.fullmatch(r'\d+(\.\d+)?', pt):
                num = pt
            elif pt in NUMW and NUMW[pt] > 0:
                num = str(NUMW[pt])
        lab = label
        if num is not None:
            lab = num + ' ' + label + ('S' if num not in ('1',) and not label.endswith('S') else '')
            prio = 0
        cands.append(dict(k0=k - (1 if num else 0), k1=k + L - 1, icon=icon, label=lab, number=num, prio=prio,
                          word=' '.join(words[q]['w'].strip(',.?!') for q in range(k - (1 if num else 0), k + L))))
        used.update(range(k, k + L))
        k += L
    for c in cands:
        c['t'] = words[c['k0']]['so']
        tw_ = ' '.join(toks[c['k0']:c['k1'] + 1])
        c['pill'] = next((lab for ph, lab in JARGON if (ph == tw_ or ph == c['label'].lower()
                                                        or ph == c['label'].lower().replace('-', ' '))
                          and lab not in ('BUYERS',)), None)
        if c['pill'] and c['pill'].replace(' ', '') == c['label'].replace(' ', ''):
            c['pill'] = None
    return sorted(cands, key=lambda c: c['t'])


def choose_big_words(P):
    if not P.opt.big_words or not P.words or P.ctype == 'WALKTHROUGH':
        return []
    words = P.words
    vis_k, vis_st = set(), set()                      # v4: never an icon AND a big word for the same idea
    for g in getattr(P, 'visuals', []):
        for c in g['chips']:
            vis_k.update(range(c['k0'], c['k1'] + 1))
            vis_st.update(stem(x) for x in re.findall(r'[A-Za-z]+', c['label'] + ' ' + c['word']))
    hook_end = P.hook_t1 if P.hook_on else 0.0
    cands = []
    for s in P.sents:
        core_ws = [re.sub(r"[^\w'?!]", '', words[k]['w']) for k in s]
        if 1 <= len(s) <= 2 and re.search(r'[?!]$', words[s[-1]]['w']):
            txt = ' '.join(core_ws).upper()
            m = re.match(r"^(.*?)([?!]+)$", txt)
            runs = [(m.group(1), WHITE), (m.group(2), ORANGE)] if m else [(txt, ORANGE)]
            cands.append(dict(k0=s[0], k1=s[-1], runs=runs, text=txt, prio=0))
    for k, w in enumerate(words):
        c = core(w['w']).replace("'", '')
        if c in BIG_TERMS:
            prev = core(words[k - 1]['w']) if k else ''
            same_sent = k and not re.search(r'[.?!]$', words[k - 1]['w'])
            if prev and same_sent and prev not in STOPS and prev not in FILLERS and len(prev) <= 6:
                runs = [(prev.upper() + ' ', WHITE), (c.upper(), ORANGE)]
                k0 = k - 1
            else:
                runs = [(c.upper(), ORANGE)]
                k0 = k
            cands.append(dict(k0=k0, k1=k, runs=runs, text=''.join(r for r, _ in runs), prio=BIG_TERMS[c]))
    for n in find_numbers(P):
        if n['money'] or n['pct']:
            big = compact_money(n['val'], n['txt']) if n['money'] else n['txt'].upper()
            cands.append(dict(k0=n['k0'], k1=n['k1'], runs=[(big, ORANGE)], text=big, prio=1))
    limit = 1 if P.tl.dur < 15 else 2
    chosen = []
    cands = [c for c in cands if not (set(range(c['k0'], c['k1'] + 1)) & vis_k)
             and not any(stem(x) in vis_st for x in re.findall(r'[A-Za-z]+', c['text'].lower())
                         if x not in STOPS and len(x) > 2)]
    for c in sorted(cands, key=lambda c: (c['prio'], words[c['k0']]['so'])):
        t0 = words[c['k0']]['so'] - 0.05
        dur_w = words[c['k1']]['eo'] - words[c['k0']]['so']
        t1 = t0 + clamp(dur_w + 0.45, 0.6, 1.0)
        if t0 < hook_end + 0.2 or t1 > P.speech_end - 0.1:
            continue
        if broll_overlaps(P, t0, t1, 0.05):                    # v6: no big word over the B-roll / bubble
            continue
        if any(abs(t0 - o['t0']) < 4.0 for o in chosen):
            continue
        c.update(t0=t0, t1=t1)
        chosen.append(c)
        if len(chosen) >= limit:
            break
    return sorted(chosen, key=lambda c: c['t0'])


# ---------------------------------------------------------------- v3 icon loops
def _xf(prim, fn):
    k, c, d = prim
    if k == 'T':
        x, y, txt, size = d
        nx, ny = fn(x, y)
        return (k, c, (nx, ny, txt, size))
    return (k, c, [fn(x, y) for x, y in d])


def _tr(p, dx, dy):
    return _xf(p, lambda x, y: (x + dx, y + dy))


def _rot(p, cx, cy, deg):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return _xf(p, lambda x, y: (cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca))


def _sc(p, cx, cy, s):
    return _xf(p, lambda x, y: (cx + (x - cx) * s, cy + (y - cy) * s))


def _bbox(prims):
    pts = [q for p in prims for q in ([p[2][:2]] if p[0] == 'T' else p[2])]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    return min(xs), min(ys), max(xs), max(ys)


def loop_prims(key, prims, t):
    """icon-specific hold loop (t = seconds since the icon landed)."""
    if t is None:
        return prims
    P_ = list(prims)
    lift = -5.0 * (0.5 - 0.5 * math.cos(2 * math.pi * t / 1.3))
    if key == 'sun':                                             # rays slowly rotate
        return P_[:2] + [_rot(p, 50, 50, 30 * t) for p in P_[2:]]
    if key == 'arrow_up':                                        # whole arrow climbs, then repeats
        d = 7.0 * (0.5 - 0.5 * math.cos(2 * math.pi * t / 1.4))
        return [_tr(P_[0], 0.6 * d, -d), _tr(P_[1], 0.6 * d, -d)] + P_[2:]
    if key == 'sparkle_house':                                   # sparkles twinkle, roof lifts
        out = [_tr(P_[0], 0, lift)] + P_[1:-3]
        for j, p in enumerate(P_[-3:]):
            x0, y0, x1, y1 = _bbox([p])
            out.append(_sc(p, (x0 + x1) / 2, (y0 + y1) / 2, 0.45 + 0.75 * abs(math.sin(math.pi * (t / 0.9 + j / 3.0)))))
        return out
    if key == 'people':                                          # people pop in one by one
        out = list(P_)
        for gi, grp in enumerate(([0, 1], [2, 3], [4, 5, 6])):
            u = (t - gi * 0.3) % 1.8
            s = 1 + 0.22 * math.sin(math.pi * u / 0.32) if 0 <= u < 0.32 else 1.0
            x0, y0, x1, y1 = _bbox([P_[i] for i in grp])
            for i in grp:
                out[i] = _sc(P_[i], (x0 + x1) / 2, y1, s)
        return out
    if key == 'coins':                                           # top coin drops in again and again
        u = (t % 1.4) / 0.45
        dy = -46 * (1 - ease_out(u)) if u < 1 else 0.0
        return P_[:3] + [_tr(p, 0, dy) for p in P_[3:]]
    if key in ('house', 'house_tag'):                            # roof lifts slightly
        return [_tr(P_[0], 0, lift)] + P_[1:]
    if key == 'houses':                                          # the orange house rises above the others
        return P_[:2] + [_tr(p, 0, lift * 1.4) for p in P_[2:]]
    if key.startswith('badge'):
        a = 7 * math.sin(2 * math.pi * t / 1.6)
        return [_rot(p, 50, 50, a) for p in P_]
    if key == 'garden':
        a = 4 * math.sin(2 * math.pi * t / 1.8)
        return [_rot(p, 50, 90, a) for p in P_[:2]] + P_[2:]
    return prims


# ---------------------------------------------------------------- v3 hero visuals
HERO_W0, HERO_W1 = 0.55 * W, 0.75 * W
BAND_Y1 = 0.35 * H                       # hero visuals live between 8 % (TOPMIN) and 35 % from the top
LABEL_KEY = {'DRY SEASON': 'DRY', 'WET SEASON': 'WET', 'WELL-PRESENTED': 'PRESENTED', 'MORE OFFERS': 'MORE',
             'STAND OUT': 'OUT', 'TIP 1': '1', 'TIP 2': '2', 'TIP 3': '3', 'FIRST HOME': 'FIRST',
             'OPEN HOME': 'OPEN', 'DAYS ON MARKET': 'DAYS', 'CAR SPACE': 'CAR', 'LAND SIZE': 'LAND',
             'AIR-CON': 'AIR', 'PET FRIENDLY': 'PET', 'DREAM HOME': 'DREAM', 'CALL ME': 'CALL'}
VIS_GAP, VIS_HOLD_MIN, VIS_HOLD_MAX = 1.8, 1.7, 3.0


def label_lines(c, lines):
    lab = c['label']
    key = c.get('number') or LABEL_KEY.get(lab)
    if key is None:
        parts = lab.split()
        key = parts[-1] if len(parts) > 1 else lab      # single word = the key part, Orange
    i = lab.find(key) if key else -1
    mark = [False] * len(lab)
    if i >= 0:
        for j in range(i, i + len(key)):
            mark[j] = True
    out, pos = [], 0
    for ln in lines:
        j = lab.find(ln, pos)
        runs = []
        for k, ch in enumerate(ln):
            col = ORANGE if (j >= 0 and mark[j + k]) else NAVY
            if runs and runs[-1][1] == col:
                runs[-1] = (runs[-1][0] + ch, col)
            else:
                runs.append((ch, col))
        out.append(runs)
        pos = j + len(ln) if j >= 0 else pos
    return out


def build_hero(c):
    """HERO graphic: icon 300-360 px + label 80-90 px Montserrat Black (Navy, white outline, key part Orange).
    Total width 55-75 % of the frame. Icon beside the label (1-2 lines) or on top of it."""
    lab = c['label']
    words = lab.split()
    opts = [[lab]]
    if len(words) >= 2:
        k = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:]))))
        opts.append([' '.join(words[:k]), ' '.join(words[k:])])
    best = None
    for lines in opts:                                              # icon beside the label
        for em in (86, 88, 90, 84, 82, 80):
            ol = max(5, int(round(em * 0.085)))
            lw = max(tw('blk', l, em) for l in lines) + 2 * ol
            for isz in (300, 320, 340, 360):
                w = isz + 26 + lw
                if HERO_W0 <= w <= HERO_W1:
                    sc = (abs(em - 86) + abs(isz - 320) / 10.0 + (len(lines) - 1) * 2)
                    if best is None or sc < best[0]:
                        best = (sc, 'h', lines, em, isz, w, ol)
    if best is None:                                                # icon on top of the label
        for em in (86, 84, 82, 80, 88, 90):
            ol = max(5, int(round(em * 0.085)))
            lw = tw('blk', lab, em) + 2 * ol
            for isz in (330, 300, 360):
                w = max(isz, lw)
                if HERO_W0 - 1 <= w <= HERO_W1 + 1:
                    best = (0, 'v', [lab], em, isz, w, ol)
                    break
            if best:
                break
    if best is None:                                                # last resort: fit the width
        em = 80
        ol = 7
        while tw('blk', lab, em) + 2 * ol > HERO_W1 and em > 56:
            em -= 2
        best = (0, 'v', [lab], em, 330, max(330, tw('blk', lab, em) + 2 * ol), ol)
    _, layout, lines, em, isz, w, ol = best
    sprs = [text_sprite(r, 'blk', em, shadow=(0, 7, 10, 0.45, BLACK), stroke=(ol, WHITE))
            for r in label_lines(c, lines)]
    ch = cap_h('blk', em)
    lgap = 0.24 * em
    block = len(lines) * ch + (len(lines) - 1) * lgap
    lw = max(i['text_w'] for _, i in sprs) + 2 * ol
    if layout == 'h':
        h = isz
        icon_c = (isz / 2.0, isz / 2.0)
        y = isz / 2.0 - block / 2.0
        labs = []
        for spr, inf in sprs:
            labs.append((spr, inf, isz + 26 + ol + inf['text_w'] / 2.0, y + ch / 2.0))
            y += ch + lgap
    else:
        h = isz + 16 + ch + 2 * ol
        icon_c = (w / 2.0, isz / 2.0)
        labs = [(sprs[0][0], sprs[0][1], w / 2.0, isz + 16 + ol + ch / 2.0)]
    ext = max(0.05 * isz, 24 if layout == 'v' else 0.0, 0.015 * h) + 4
    return dict(c=c, layout=layout, lines=lines, em=em, isz=isz, w=w, h=h, icon_c=icon_c, labs=labs, ol=ol,
                ch=ch, ext=ext)


# ---------------------------------------------------------------- v4 spoken visuals: in sync, in real space
VIS_HOLD_MIN, VIS_HOLD_MAX = 1.2, 3.0
VIS_MIN_W = 0.45 * W                      # a visual is never narrower than 45 % of the frame
SIDE_GAP = 26                             # px between a visual and the face (plus the slack)
EDGE = 16


def schedule_visuals(P):
    """every matched concept gets a visual that STARTS on its word (0.1 s before it). Close visuals: the first
    one's hold is shortened (min 1.2 s) or they cross-fade - a visual is never delayed."""
    if not P.opt.visuals or not P.words:
        return []
    cands = visual_candidates(P)
    if getattr(P, 'broll', None):                       # v6: B-roll wins; the icon moves to the next free time
        P.icon_moves = []                               # the same idea is said, or is dropped
        free = [c for c in cands if not broll_overlaps(P, c['t'] - 0.1, c['t'] - 0.1 + VIS_HOLD_MIN, 0.05)]
        for c in cands:
            if c in free:
                continue
            nxt = next((o for o in free if o['label'] == c['label'] and o['t'] > c['t']), None)
            P.icon_moves.append((c['label'], c['t'], nxt['t'] if nxt else None))
        cands = free
    keep = [c for c in cands
            if not any(o is not c and abs(o['t'] - c['t']) < 1.2 and o['prio'] < c['prio'] for o in cands)]
    end_lim = P.speech_end - 0.05
    fpsf = float(P.fps)
    groups, used = [], set()
    for c in keep:
        if c['label'] in used:
            continue
        t0 = max(0.0, c['t'] - 0.1)
        if t0 + VIS_HOLD_MIN > end_lim + 1e-6:
            continue
        photo = P.photos.get(c['icon']) if P.photos else None
        groups.append(dict(chips=[c], t0=t0, photo=photo, moved=t0 - c['t'], why=''))
        used.add(c['label'])
    for gi, g in enumerate(groups):
        t1 = min(g['t0'] + (2.6 if g['photo'] else VIS_HOLD_MAX), end_lim)
        t1 = min([t1] + [b['t0'] - 0.05 for b in getattr(P, 'broll', []) if b['t0'] > g['t0']])
        if gi + 1 < len(groups):
            nxt = groups[gi + 1]['t0']
            if nxt < t1:
                if nxt - g['t0'] >= VIS_HOLD_MIN:
                    t1 = nxt                                   # shorten the hold
                else:
                    t1 = nxt + 6 / fpsf                        # cross-fade into the next one
                    g['xfade'] = True
        g['t1'] = t1
    return groups


def trim_for_bigwords(P):
    for g in P.visuals:
        for b in P.bigwords:
            if g['t0'] < b['t0'] < g['t1'] and b['t0'] - g['t0'] >= VIS_HOLD_MIN:
                g['t1'] = b['t0']


def side_room(P, t0, t1):
    fs = faces_out(P, t0, t1, 1.0 / float(P.fps))
    if not fs:
        return W - 48.0, 'R', fs
    fx0, fx1 = min(f[0] for _, f in fs), max(f[2] for _, f in fs)
    right = (W - EDGE) - (fx1 + SIDE_GAP)
    left = (fx0 - SIDE_GAP) - EDGE
    return max(left, right), ('R' if right >= left else 'L'), fs


def force_wide_for_visuals(P):
    """a zoomed shot that leaves no room (>= 45 % width) beside his head becomes the wide shot for that visual
    (no moving him down, no blurred band)."""
    need = VIS_MIN_W / 0.97 + 2
    widened = []
    for g in P.visuals:
        if g.get('photo'):
            continue
        room, _, _ = side_room(P, g['t0'], g['t1'])
        if room >= need:
            continue
        new = []
        for z in P.zones:
            if z['t1'] <= g['t0'] or z['t0'] >= g['t1'] or z['z'] <= 1.0 + 1e-3:
                new.append(z)
                continue
            a, b = max(z['t0'], g['t0']), min(z['t1'], g['t1'])
            if a - z['t0'] < 0.3:
                a = z['t0']
            if z['t1'] - b < 0.3:
                b = z['t1']
            if a > z['t0']:
                new.append(dict(z, t0=z['t0'], t1=a))
            new.append(dict(z, t0=a, t1=b, z=1.0, level='WIDE'))
            if b < z['t1']:
                new.append(dict(z, t0=b, t1=z['t1']))
        P.zones = new
        refresh_crops(P)
        widened.append(g['chips'][0]['label'])
    merged = []
    for z in P.zones:
        if merged and abs(merged[-1]['z'] - z['z']) < 1e-3 and abs(merged[-1].get('shift', 0) - z.get('shift', 0)) < 1:
            merged[-1]['t1'] = z['t1']
        else:
            merged.append(z)
    P.zones = merged
    refresh_crops(P)
    return widened


def build_hero_fit(c, rw, rh):
    """biggest hero that fits rw x rh: label cap height >= 45 % of the icon, width >= 45 % of the frame."""
    lab = c['label']
    words = lab.split()
    opts = [[lab]]
    if len(words) >= 2:
        k = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:]))))
        opts.append([' '.join(words[:k]), ' '.join(words[k:])])
    elif '-' in lab:
        a, b = lab.split('-', 1)
        opts.append([a + '-', b])
    best = None
    for lines in opts:
        n = len(lines)
        for em in range(150, 44, -2):
            ol = max(5, int(round(em * 0.10)))
            lw = max(tw('blk', l, em) for l in lines) + 2 * ol
            ch = cap_h('blk', em)
            block = n * ch + (n - 1) * 0.24 * em + 2 * ol
            for layout in ('v', 'h'):
                if layout == 'v':
                    I = min(ch / 0.45, 300, rh - 14 - block)
                    w, h = max(I, lw), I + 14 + block
                else:
                    I = min(ch / 0.45, 300, rh, rw - 24 - lw)
                    w, h = I + 24 + lw, max(I, block)
                if I < 90 or w > rw or h > rh:
                    continue
                wide = w >= VIS_MIN_W - 1
                sc = (1000 if wide else 0) + ch + 0.5 * I - 3 * (n - 1) - (500 if min(len(l) for l in lines) <= 3 else 0)
                if best is None or sc > best[0]:
                    best = (sc, layout, lines, em, int(I), w, h, ol, ch)
    if best is None:
        return None
    _, layout, lines, em, I, w, h, ol, ch = best
    sprs = [text_sprite(r, 'blk', em, shadow=(0, 7, 10, 0.45, BLACK), stroke=(ol, WHITE))
            for r in label_lines(c, lines)]
    lgap = 0.24 * em
    labs = []
    if layout == 'h':
        block = len(lines) * ch + (len(lines) - 1) * lgap
        y = h / 2.0 - block / 2.0
        icon_c = (I / 2.0, h / 2.0)
        for spr, inf in sprs:
            labs.append((spr, inf, I + 24 + ol + inf['text_w'] / 2.0, y + ch / 2.0))
            y += ch + lgap
    else:
        icon_c = (w / 2.0, I / 2.0)
        y = I + 14 + ol
        for spr, inf in sprs:
            labs.append((spr, inf, w / 2.0, y + ch / 2.0))
            y += ch + lgap
    return dict(c=c, layout=layout, lines=lines, em=em, isz=I, w=w, h=h, icon_c=icon_c, labs=labs, ol=ol, ch=ch,
                ext=max(0.05 * I, 24 if layout == 'v' else 0.0, 0.015 * h) + 4)


def vis_rect(g, t, P=None):
    rs = g.get('rects', [])
    for i, (a, b, r) in enumerate(rs):
        if a - 1e-6 <= t < b:
            if i and P is not None and abs(a - P.hook_t1) < 1e-3:
                he = _hook_ease(P, t)
                if he is not None and he[1] < 1:
                    r0, w = rs[i - 1][2], he[1]
                    return tuple(r0[j] * (1 - w) + r[j] * w for j in range(4))
            return r
    return g['rect']


def _regions(P, t0, t1, top):
    fs = faces_out(P, t0, t1, 1.0 / float(P.fps))
    if not fs:
        return {'upper area': (EDGE, top, W - EDGE, 0.35 * H)}
    fx0, fx1 = min(f[0] for _, f in fs), max(f[2] for _, f in fs)
    chin = max(f[3] for _, f in fs)
    htop = min(head_top(f) for _, f in fs)
    bot = min(chin + 10, CAP_MIN_Y - 40)
    return {'beside his head (right)': (fx1 + SIDE_GAP, top, W - EDGE, bot),
            'beside his head (left)': (EDGE, top, fx0 - SIDE_GAP, bot),
            'above his head': (EDGE, top, W - EDGE, htop - HEAD_GAP)}


def place_visuals(P):
    """fit each hero into the REAL free space beside his head (or above it if there is room) - framing untouched.
    If the framing cuts while a visual is up (end of the hook), the visual jumps with the cut."""
    hook_r = None
    if P.hook_on and P.hb:
        hook_r = P.hb['rect']
    elif P.hook_on and P.hookbox:
        hook_r = P.hookbox['rect']
    out = []
    for g in P.visuals:
        if g.get('photo'):
            out.append(g)
            continue
        c = g['chips'][0]
        cuts = [g['t0']]
        prev = None
        for z in P.zones:
            if g['t0'] < z['t0'] < g['t1'] and prev is not None and abs(z.get('shift', 0) - prev.get('shift', 0)) > 0.5:
                cuts.append(z['t0'])
            prev = z
        cuts.append(g['t1'])
        segs = []
        for a, b in zip(cuts[:-1], cuts[1:]):
            top = TOPMIN
            if hook_r is not None and a < P.hook_t1:
                top = max(top, hook_r[3] + 44)
            hds = [h for h in getattr(P, 'gfx_heads', []) if h['t0'] < b and h['t1'] > a and h.get('mode') != 'chest']
            if hds:                                                      # v8g: under the one-line header
                top = max(top, max(h['rect'][3] for h in hds) + 24)
            a_m = a + (HOOK_EASE / float(P.fps) if abs(a - P.hook_t1) < 1e-3 and P.hook_on else 0.0)
            segs.append((a, b, _regions(P, min(a_m, b - 0.04), b, top)))
        best = None
        for name in segs[0][2]:
            rs = [sg[2][name] for sg in segs]
            rw = min(r[2] - r[0] for r in rs)
            rh = min(r[3] - r[1] for r in rs)
            if rw < 200 or rh < 120:
                continue
            hr = build_hero_fit(c, rw * 0.97, rh - 30)
            if hr is None:
                continue
            sc = (1000 if hr['w'] >= VIS_MIN_W - 1 else 0) + hr['ch'] + 0.5 * hr['isz']
            if best is None or sc > best[0]:
                best = (sc, name, hr, rs)
        if best is None:
            log('    (visual "%s" dropped: no free space next to his head)' % c['label'])
            continue
        _, name, hr, rs = best
        g['hero'], g['w'], g['h'], g['ext'], g['mode'] = hr, hr['w'], hr['h'], hr['ext'], name
        rects = []
        for (a, b, _), (x0, y0, x1, y1) in zip(segs, rs):
            if 'right' in name:
                rx = x1 - 0.015 * hr['w'] - hr['w']                # outer edge: the slack stays next to his face
            elif 'left' in name:
                rx = x0 + 0.015 * hr['w']
            else:
                rx = (x0 + x1) / 2.0 - hr['w'] / 2.0
            cy = (y0 + y1) / 2.0 - 6
            rects.append((a, b, (rx, cy - hr['h'] / 2.0, rx + hr['w'], cy + hr['h'] / 2.0)))
        g['rects'] = rects
        g['rect'] = rects[0][2]
        out.append(g)
    P.visuals = out


def layout_group(P, g):
    if not g.get('photo'):                       # heroes are sized later by place_visuals()
        g['w'], g['h'], g['ext'], g['rect'] = 0, 0, 0, (0, 0, 0, 0)
        return g
    if g.get('photo'):
        cw, chh = int(0.87 * W), int(0.45 * H - TOPMIN)
        g['w'], g['h'], g['ext'] = cw, chh, 4
        g['rect'] = (W / 2 - cw / 2, TOPMIN, W / 2 + cw / 2, TOPMIN + chh)
        return g
    hr = build_hero(g['chips'][0])
    g['hero'] = hr
    g['w'], g['h'], g['ext'] = hr['w'], hr['h'], hr['ext']
    return g


def place_group(P, g, top, cx=None):
    g['top'] = top
    cx = W / 2 if cx is None else cx
    g['rect'] = (cx - g['w'] / 2, top, cx + g['w'] / 2, top + g['h'])


def draw_visuals(P, fr, t, bl, stats):
    fpsf = float(P.fps)
    for g in P.visuals:
        if not (g['t0'] <= t < g['t1']):
            continue
        fo = (g['t1'] - t) * fpsf
        if g.get('photo'):
            draw_photo(P, fr, t, g, bl, clamp(fo / 4.0, 0, 1))
            continue
        hr = g['hero']
        c = hr['c']
        f = (t - g['t0']) * fpsf
        out_a = clamp(fo / 6.0, 0, 1)                                    # OUT: 90 % + fade over 6 frames
        out_s = 0.90 + 0.10 * out_a
        tl = t - g['t0'] - DRAW_F / fpsf
        br = 1 + 0.015 * (1 - math.cos(2 * math.pi * tl / 1.6)) if tl > 0 else 1.0   # breathe 1.00<->1.03
        S_ = br * out_s
        x0, y0 = vis_rect(g, t, P)[0], vis_rect(g, t, P)[1]
        gx, gy = x0 + hr['w'] / 2.0, y0 + hr['h'] / 2.0
        prog = clamp(f / float(DRAW_F), 0, 1)                            # IN: draw-on over 8 frames
        if f < DRAW_F / 2.0:
            pop = 0.70 + 0.40 * ease_out(f / (DRAW_F / 2.0))             # pop 70 -> 110 -> 100 %
        elif f < DRAW_F:
            pop = 1.10 - 0.10 * ease_io((f - DRAW_F / 2.0) / (DRAW_F / 2.0))
        else:
            pop = 1.0
        lt = (t - g['t0'] - DRAW_F / fpsf) if f >= DRAW_F else None
        ic = pil_to_pm(render_icon(c['icon'], hr['isz'], prog, lt))
        icx, icy = x0 + hr['icon_c'][0], y0 + hr['icon_c'][1]
        sx, sy = gx + (icx - gx) * S_, gy + (icy - gy) * S_
        boxes = [bl.blit_scaled(fr, ic, sx, sy, pop * S_, clamp(f / 3.0, 0, 1) * out_a, 'visual')]
        iz = hr['isz'] / 2.0 * pop * S_
        drawn = [(sx - iz, sy - iz, sx + iz, sy + iz)]
        fl = f
        if fl >= 0:                                                      # label comes in WITH the icon (5 frames)
            a = ease_out((fl + 1) / float(LABEL_F + 1))
            dy = 24 * (1 - a)
            for spr, inf, lcx, lcy in hr['labs']:
                h_, w_ = spr.shape[:2]
                ox = w_ / 2.0 - inf['cap_x0'] - inf['text_w'] / 2.0
                oy = h_ / 2.0 - inf['cap_y0'] - inf['cap_h'] / 2.0
                px, py = gx + (x0 + lcx - gx) * S_, gy + (y0 + lcy + dy - gy) * S_
                bl.blit_scaled(fr, spr, px + ox * S_, py + oy * S_, S_, a * out_a, 'visual')
                hw, hh = (inf['text_w'] / 2.0 + hr['ol']) * S_, (inf['cap_h'] / 2.0 + hr['ol']) * S_
                drawn.append((px - hw, py - hh, px + hw, py + hh))
        u = (min(r[0] for r in drawn), min(r[1] for r in drawn), max(r[2] for r in drawn), max(r[3] for r in drawn))
        stats['vis_rects'].append((t, u, P.visuals.index(g)))
        del boxes


def top_elements(P):
    """(kind, t0, t1, bottom, margin) - head top must stay at least margin below 'bottom'. v4: hook only -
    spoken visuals never move him down."""
    els = []
    if P.hook_on and P.hb:
        els.append(('hookb', P.hook_t0, P.hook_t1, P.hb['want_head'], 0))
    elif P.hook_on and P.hookbox:
        els.append(('hook', P.hook_t0, P.hook_t1, P.hookbox['rect'][3], 24))
    return els


def solve_headroom(P):
    if P.hook_on and not split_zones(P, P.hook_t1):
        for k, z in enumerate(P.zones):                   # plain split: headroom must end with the hook
            if z['t0'] + 0.05 < P.hook_t1 < z['t1'] - 0.05:
                P.zones.insert(k + 1, dict(z, t0=P.hook_t1))
                z['t1'] = P.hook_t1
                break
    for z in P.zones:
        z['shift'] = 0.0
    refresh_crops(P)
    for g in P.visuals:
        if g.get('photo'):
            place_group(P, g, TOPMIN)
    dropped = []
    for it in range(4):
        changed = False
        for z in P.zones:
            need = 0.0
            for kind, t0, t1, bottom, margin in top_elements(P):
                a, b = max(t0, z['t0']), min(t1, z['t1'])
                if b <= a:
                    continue
                saved = z['shift']
                z['shift'] = 0.0
                zone_crop(P, z)
                fs = faces_out(P, a, b, 0.08)
                z['shift'] = saved
                zone_crop(P, z)
                if not fs:
                    continue
                top = min(head_top(f) for _, f in fs)
                need = max(need, bottom + margin - top)
            ns = float(math.ceil(max(0.0, need) / 4.0) * 4)
            if abs(ns - z['shift']) > 0.5:
                z['shift'] = ns
                zone_crop(P, z)
                changed = True
        for z in [z for z in P.zones if z['shift'] > MAX_SHIFT]:
            if z['z'] > 1.0:                               # try the wide shot first
                z['z'], z['level'] = 1.0, 'WIDE'
                z['shift'] = 0.0
                zone_crop(P, z)
                changed = True
                continue
        if not changed:
            break
    for z in P.zones:
        z['shift'] = min(z['shift'], MAX_SHIFT)
        zone_crop(P, z)
    merged = []
    for z in P.zones:
        if merged and abs(merged[-1]['z'] - z['z']) < 1e-3 and abs(merged[-1]['shift'] - z['shift']) < 1:
            merged[-1]['t1'] = z['t1']
        else:
            merged.append(z)
    P.zones = merged
    for z in P.zones:
        mid0, mid1 = P.tl.o2s(z['t0']), P.tl.o2s(max(z['t0'], z['t1'] - 1e-3))
        fs = P.track.span(mid0, mid1)
        z['face'] = (tuple(np.median([[f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h']] for f in fs], axis=0))
                     if fs else None)
        zone_crop(P, z)
    return dropped


# ---- captions
def cap_word(w):
    return re.sub(r"[,.;:]+$", '', w).replace('-', ' ')            # v8b: "three bedroom", never "three-bedroom"


def cap_dw(P, q):
    return len(cap_word(P.words[q]['w']).split())


def cap_row_w(P, g, em):
    txt = ' '.join(cap_word(P.words[q]['w']) for q in g)
    return tw('blk', txt, em) + KC_GAP * em * (len(g) - 1)


def cap_rows(P, g, em):
    """v8b: the phrase on 1 row, or split into 2 balanced rows; None if it does not fit."""
    maxw = CAP_MAXW - 52
    if cap_row_w(P, g, em) <= maxw:
        return [list(g)]
    best = None
    keep = getattr(P, 'cap_keep', set())
    for k in range(1, len(g)):
        wa, wb = cap_row_w(P, g[:k], em), cap_row_w(P, g[k:], em)
        if max(wa, wb) > maxw:
            continue
        sc = abs(wa - wb)
        if len(g) >= 3 and (k == 1 or k == len(g) - 1):       # v8f: never one word alone on a row
            sc += 5000
        if (g[k - 1], g[k]) in keep:
            sc += 2000
        if best is None or sc < best[0]:
            best = (sc, [list(g[:k]), list(g[k:])])
    return best[1] if best else None


def phrases_of(P):
    """v8b: split each sentence into phrases of 3-8 words on 1 or 2 rows (DP); never 1-2 words left alone -
    a short sentence ("Thank you.") joins its neighbour."""
    out = []
    em = P.cap_em
    sents = [list(s) for s in P.sents]
    k = 0
    while len(sents) > 1 and k < len(sents):
        if sum(cap_dw(P, q) for q in sents[k]) <= 2:
            if k + 1 < len(sents):
                sents[k + 1] = sents[k] + sents[k + 1]
            else:
                sents[k - 1] = sents[k - 1] + sents[k]
            sents.pop(k)
            k = 0
            continue
        k += 1
    wins = [(c['t0'] - 0.2, c['t1'] + 0.2, (c.get('rect_n') or (0, 0, CARD_WT * W, 0))) for c in
            getattr(P, 'gfx_cards', []) if c['kind'] == 'photo' and c.get('shows')]

    def tab_w(g):                                            # v8h: on a card the phrase must fit the tab (1 row)
        t0_, t1_ = P.words[g[0]]['so'], P.words[g[-1]]['eo']
        hit = [r for a, b, r in wins if t0_ < b and t1_ > a]
        return min(r[2] - r[0] for r in hit) - 70 - 52 if hit else None
    for ws in sents:
        n = len(ws)
        total = sum(cap_dw(P, q) for q in ws)
        best = [0.0] + [1e18] * n
        back = [0] * (n + 1)
        for j in range(1, n + 1):
            for size in range(1, 9):
                i = j - size
                if i < 0:
                    break
                g = ws[i:j]
                kp = getattr(P, 'cap_keep', set())
                if (j < n and (ws[j - 1], ws[j]) in kp) or (i > 0 and (ws[i - 1], ws[i]) in kp):
                    continue                                    # v8f: "two car park property" stays together
                dw = sum(cap_dw(P, q) for q in g)
                rows = cap_rows(P, g, em) or cap_rows(P, g, em * 0.86)
                if rows is None and size > 1:
                    continue
                tw_ = tab_w(g) if wins else None             # v8h: on a card tab it must fit 1-2 rows
                if tw_ is not None and size > 1 and cap_row_w(P, g, 60) > tw_ and not any(
                        cap_row_w(P, g[:k_], 60) <= tw_ and cap_row_w(P, g[k_:], 60) <= tw_ and
                        (g[k_ - 1], g[k_]) not in kp for k_ in range(1, len(g))):
                    continue
                gaps = [P.words[b]['so'] - P.words[a]['eo'] for a, b in zip(g[:-1], g[1:])]
                cost = {1: 9.0, 2: 6.0, 3: 0.0, 4: 0.2, 5: 0.6, 6: 1.2, 7: 2.0}.get(dw, 3.0 + dw - 8)
                cost += 60.0 if (dw <= 2 and total > dw) else 0.0
                cost += (1.2 if rows and len(rows) == 2 else 0.0) + (5.0 if gaps and max(gaps) > 0.6 else 0.0)
                if best[i] + cost < best[j]:
                    best[j], back[j] = best[i] + cost, i
        groups, j = [], n
        while j > 0:
            groups.insert(0, ws[back[j]:j])
            j = back[j]
        out += groups
    return out


def split_for_tab(P, g, maxw, em):
    """v8h: a caption that will sit on a card's title tab is split into phrases of >= 3 words that fit the tab
    on one row (never one or two words left alone; "keep" phrases stay together)."""
    n = len(g)
    if n < 6 or cap_row_w(P, g, em) <= maxw:
        return [g]
    kp = getattr(P, 'cap_keep', set())
    best = [0.0] + [1e18] * n
    back = [0] * (n + 1)
    for j in range(3, n + 1):
        for i in range(0, j - 2):
            if best[i] >= 1e17 or (i > 0 and (g[i - 1], g[i]) in kp):
                continue
            wd = cap_row_w(P, g[i:j], em)
            cost = 1.0 + (0.0 if wd <= maxw else 100.0 + (wd - maxw))
            if best[i] + cost < best[j]:
                best[j], back[j] = best[i] + cost, i
    if best[n] >= 1e17:
        return [g]
    out, j = [], n
    while j > 0:
        out.insert(0, g[back[j]:j])
        j = back[j]
    return out


def layout_captions(P):
    caps = []
    groups = phrases_of(P)
    wins = [(c['t0'] - 0.2, c['t1'] + 0.2, (c.get('rect_n') or (0, 0, CARD_WT * W, 0))) for c in
            getattr(P, 'gfx_cards', []) if c['kind'] == 'photo' and c.get('shows')]
    for gi, g in enumerate(groups):
        t0 = P.words[g[0]]['so']
        nxt = P.words[groups[gi + 1][0]]['so'] if gi + 1 < len(groups) else None
        t1 = P.words[g[-1]]['eo'] + 0.25
        if nxt is not None:
            t1 = nxt if nxt - P.words[g[-1]]['eo'] < 0.6 else min(t1, nxt)
        t1 = min(t1, P.tl.dur - 1.0 / float(P.fps))
        txts = [cap_word(P.words[q]['w']) for q in g]
        full = ' '.join(txts)
        em = P.cap_em
        rows = cap_rows(P, g, em)
        while rows is None and em > 0.80 * P.cap_em:
            em -= 2
            rows = cap_rows(P, g, em)
        rows = rows or [list(g)]
        if len(rows) > 1 and min(len(r) for r in rows) == 1:      # v8h: no word left alone on a row - one row a
            for e2 in range(int(em) - 2, int(max(60, 0.70 * P.cap_em)) - 1, -2):   # smaller (>= 60 px), or a better split
                if max(60, e2) == e2 and cap_row_w(P, g, e2) <= CAP_MAXW - 52:
                    em, rows = e2, [list(g)]
                    break
            else:
                if len(g) >= 4:
                    k_ = max(range(2, len(g) - 1), key=lambda q: -abs(cap_row_w(P, g[:q], em) - cap_row_w(P, g[q:], em)))
                    if max(cap_row_w(P, g[:k_], em), cap_row_w(P, g[k_:], em)) <= CAP_MAXW - 52:
                        rows = [list(g[:k_]), list(g[k_:])]
        caps.append(dict(words=g, txts=txts, text=full, t0=t0, t1=t1, em=em, rows=rows,
                         w=max(cap_row_w(P, r, em) for r in rows)))
    for c in caps:
        place_caption(P, c)
    return caps


def place_caption(P, c, extra_drop=0.0):
    em = c['em']
    fsx = faces_out(P, c['t0'], c['t1'], 0.04)
    if getattr(P, 'gfx_ready', False):                  # v8b: under a card the caption moves to the navy strip
        fsx = [(t, f) for t, f in fsx if gfx_cap_mode(P, t) is None]
    fb = max([f[3] for _, f in fsx], default=0.0)
    ch = cap_h('blk', em)
    pad_y, pad_x = 16, 26
    nr = len(c.get('rows', [1]))
    c['line_h'] = ch + 0.42 * em
    hbox = ch + 0.22 * em + 2 * pad_y + (nr - 1) * c['line_h']
    top = max(fb + 40 + extra_drop + 0.025 * hbox, 0.5 * (CAP_CY0 + CAP_CY1) - hbox / 2)   # v8g: centre ~78 %
    if broll_overlaps(P, c['t0'], c['t1']):              # v6 B-roll: lowest line
        top = CAP_MAX_Y
    if gfx_plan_overlaps(P, c['t0'], c['t1']):          # v8b: under the plan panel AND under his chin
        top = max(top, max(x['rect'][3] for x in P.gfx_cards if x['kind'] == 'plan') + 24)
    over = top + hbox > CAP_MAX_Y - 0.025 * hbox
    if over:
        top = CAP_MAX_Y - 0.025 * hbox - hbox
    if (over and c.get('rows') is not None
            and em > 0.70 * P.cap_em):
        # v8b: no room under his chin -> smaller caption (one row if it fits), never on his face
        em2 = em - 4
        rows = cap_rows(P, c['words'], em2)
        if rows is not None and len(rows) > 1 and cap_rows(P, c['words'], em2 * 0.92) is not None \
                and len(cap_rows(P, c['words'], em2 * 0.92)) == 1:
            em2, rows = em2 * 0.92, cap_rows(P, c['words'], em2 * 0.92)
        if rows is not None:
            c['em'], c['rows'] = em2, rows
            c['w'] = max(cap_row_w(P, r, em2) for r in rows)
            c.pop('kc', None)
            P.capcache = {}
            return place_caption(P, c, extra_drop)
    box = (CAP_CX - c['w'] / 2 - pad_x, top, CAP_CX + c['w'] / 2 + pad_x, top + hbox)
    c.update(cx=CAP_CX, cy=top + hbox / 2, box_rect=box, face_bottom=fb, faces=fsx, pad=(pad_x, pad_y))


def caption_sprite(P, c, j):
    key = (id(c), j, c.get('boxed', False))
    if key in P.capcache:
        return P.capcache[key]
    runs = []
    for k, t in enumerate(c['txts']):
        runs.append((t + (' ' if k + 1 < len(c['txts']) else ''), ORANGE if k == j else WHITE))
    box = (NAVY, 0.70, c['pad'][0], c['pad'][1], 14) if c.get('boxed') else None
    spr = text_sprite(runs, 'blk', c['em'], shadow=(0, 5, 9, 0.62, BLACK), box=box)
    P.capcache[key] = spr
    return spr


# ------------------------------------------------------------------ self-check (planning)
def self_check(P):
    res = []

    def chk(ok, msg):
        res.append((ok, msg))

    for i, c in enumerate(P.caps):
        br = c['box_rect']
        sc = 1.05                                                # pop overshoot
        cx, cy = (br[0] + br[2]) / 2, (br[1] + br[3]) / 2
        brs = (cx - (cx - br[0]) * sc, cy - (cy - br[1]) * sc, cx + (br[2] - cx) * sc, cy + (br[3] - cy) * sc)
        hit = [f for _, f in c['faces'] if rect_hit(brs, f)]
        chk(not hit, 'caption %02d "%s"  y %d-%d  face bottom %d  -> %s' % (
            i + 1, c['text'], brs[1], brs[3], c['face_bottom'], 'clear of face' if not hit else 'OVERLAPS FACE'))
        chk(brs[3] <= CAP_MAX_Y + 0.5, 'caption %02d bottom %d <= 85%% (%d)' % (i + 1, brs[3], CAP_MAX_Y))
        chk(br[0] >= CAP_X0 - 0.5 and br[2] <= CAP_X1 + 0.5,
            'caption %02d x %d-%d inside 6%%-82%% (%d-%d)' % (i + 1, br[0], br[2], CAP_X0, CAP_X1))
    for gi, g in enumerate(P.visuals):
        c = g['chips'][0]
        names = c['label']
        d = g['t0'] - c['t']
        chk(abs(d) <= 0.2 + 1e-6, 'visual "%s" starts %.2fs, "%s" said %.2fs (%+.2fs, within +-0.2 s)'
            % (names, g['t0'], c['word'], c['t'], d))
        g['readable'] = g['t0'] + LABEL_F / float(P.fps)
        chk(g['readable'] - c['t'] <= 0.2 + 1e-6, 'visual "%s" label fully readable at %.2fs (%+.2fs after the word, <= 0.2 s)'
            % (names, g['readable'], g['readable'] - c['t']))
        hold = g['t1'] - g['t0']
        chk(hold >= VIS_HOLD_MIN - 1e-6 or g.get('xfade'), 'visual "%s" holds %.2fs (>= 1.2 s%s)'
            % (names, hold, ', cross-fades into the next' if g.get('xfade') else ''))
        if g.get('photo'):
            fs = faces_out(P, g['t0'], g['t1'], 1.0 / float(P.fps))
            gap = min([head_top(f) for _, f in fs], default=1e9) - g['rect'][3]
            chk(gap >= 20, 'photo "%s" %dpx above the top of the head' % (names, gap if gap < 1e8 else -1))
            continue
        hr = g['hero']
        chk(hr['ch'] >= 0.45 * hr['isz'] - 0.5 and hr['w'] >= VIS_MIN_W - 1,
            'visual "%s" %s: icon %dpx, label %dpx Montserrat Black, cap %dpx = %d%% of the icon (>= 45%%), '
            'width %d%% of the frame (>= 45%%)' % (names, g.get('mode', ''), hr['isz'], hr['em'], hr['ch'],
                                                 round(100 * hr['ch'] / hr['isz']), round(100 * hr['w'] / W)))
    for b in P.bigwords:
        dup = [g['chips'][0]['label'] for g in P.visuals
               if set(range(b['k0'], b['k1'] + 1)) & set(range(g['chips'][0]['k0'], g['chips'][0]['k1'] + 1))]
        chk(not dup, 'big word "%s" is not also an icon%s' % (b['text'], (' (duplicate of %s)' % dup) if dup else ''))
    for b in P.bigwords:
        fs = faces_out(P, b['t0'], b['t1'], 1.0 / float(P.fps))
        hit = [f for _, f in fs if rect_hit(b['rect'], f)]
        chk(not hit, 'big word "%s" %.1f-%.1fs  y %d-%d  -> %s' % (b['text'], b['t0'], b['t1'], b['rect'][1],
                                                                   b['rect'][3], 'clear of face' if not hit else 'ON FACE'))
    if P.hook_on and P.hookbox and not P.hb:
        fs = faces_out(P, P.hook_t0, P.hook_t1)
        gap = min([f[1] for _, f in fs], default=1e9) - P.hookbox['rect'][3]
        chk(gap >= 0, 'hook box "%s" %d-%dpx, %dpx above the face' % (
            P.hookbox['text'], P.hookbox['rect'][1], P.hookbox['rect'][3], gap if gap < 1e8 else -1))
    return res


# ------------------------------------------------------------------ 9. look
def make_grade(cinematic=False):
    x = np.arange(256) / 255.0
    if cinematic:                                       # v7 cinematic look
        s = x + 0.30 * (x * x * (3 - 2 * x) - x)        # gentle S-curve
        k = 0.78                                        # highlight roll-off: soft shoulder above 78 %
        hi = s > k
        s = np.where(hi, k + (1 - k) * np.tanh((s - k) / (1 - k) * 1.25) / np.tanh(1.25), s)
        ws = np.clip(1 - s / 0.45, 0, 1) ** 1.4         # shadows weight -> cooler
        wh = np.clip((s - 0.30) / 0.55, 0, 1) * np.clip((1.02 - s) / 0.25, 0, 1)   # mids / skin -> warmer
        r = np.clip(s + 0.040 * wh - 0.018 * ws, 0, 1)
        g = np.clip(s + 0.010 * wh - 0.002 * ws, 0, 1)
        b = np.clip(s - 0.036 * wh + 0.030 * ws, 0, 1)
    else:
        con = np.clip(x - 0.035 * np.sin(2 * np.pi * x), 0, 1)
        b = np.clip(con * 0.965, 0, 1)
        g = np.clip(con * 1.005, 0, 1)
        r = np.clip(con * 1.035 + 0.004, 0, 1)
    lut = np.stack([b, g, r], -1).reshape(1, 256, 3)
    lut = (lut * 255 + 0.5).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rr = np.sqrt(((xx / W) * 2 - 1) ** 2 + ((yy / H) * 2 - 1) ** 2) / math.sqrt(2)
    vig = 1.0 - 0.15 * np.clip((rr - 0.30) / 0.70, 0, 1) ** 1.5
    return lut, vig[..., None].astype(np.float32)


def grade(img, lut, vig):
    img = cv2.LUT(img, lut)
    f = img.astype(np.float32)
    gray = f[..., 0:1] * 0.114 + f[..., 1:2] * 0.587 + f[..., 2:3] * 0.299
    f = gray + 0.95 * (f - gray)
    f *= vig
    return np.clip(f, 0, 255).astype(np.uint8)


def make_grain(n=6, seed=5):
    """1.5 % fine luminance grain (sigma = 1.5 % of full scale), a few pre-made plates."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        g = rng.standard_normal((H, W)).astype(np.float32)
        g = cv2.GaussianBlur(g, (0, 0), 0.6)
        g *= (GRAIN * 255.0) / (g.std() + 1e-6)
        out.append(g[..., None].astype(np.int16))
    return out


def add_grain(P, img, fi):
    if not getattr(P, 'grain', None):
        return img
    g = P.grain[(fi * 7 + 3) % len(P.grain)]
    return np.clip(img.astype(np.int16) + g, 0, 255).astype(np.uint8)


def zoom_blur(img, cx, cy, r, n=5):
    """radial / zoom motion blur: average of n copies scaled 1 .. r about (cx, cy)."""
    if abs(r - 1) < 1e-3:
        return img
    acc = img.astype(np.float32)
    for k in range(1, n):
        s = 1 + (r - 1) * k / (n - 1.0)
        M = np.array([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]], np.float32)
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    return (acc / n).astype(np.uint8)


# ------------------------------------------------------------------ v7 transitions, impact, pace
def cta_start(P):
    for s in P.sents:
        if CTA_RE.search(' '.join(P.words[k]['w'] for k in s)):
            return P.words[s[0]]['so'] - 0.1
    return P.speech_end


def plan_transitions(P):
    """every B-roll in / out + about every 2nd-3rd other cut; never in the hook, the call to action or the end card;
    never two of the same type in a row."""
    P.transitions = []
    if not P.opt.transitions or not P.words:
        return []
    fpsf = float(P.fps)
    lo = (P.hook_t1 + HOOK_EASE / fpsf + 0.15) if P.hook_on else 1.6
    cta0 = min(cta_start(P), P.speech_end)
    items = []
    for b in P.broll:
        items.append((b['t0'], 'B-roll in "%s"' % b['word'], True))
        items.append((b['t1'], 'B-roll out', True))
    for zp, z in zip(P.zones[:-1], P.zones[1:]):
        t = z['t0']
        if broll_at(P, t - 0.02) or broll_at(P, t + 0.02) or any(abs(t - i[0]) < 0.35 for i in items if i[2]):
            continue
        if abs(zp['z'] - z['z']) < 1e-3:
            continue
        items.append((t, 'cut %d%% -> %d%%' % (round(zp['z'] * 100), round(z['z'] * 100)), False))
    items.sort()
    pattern, pi, count, last = (2, 3), 0, 0, -9.0
    for t, why, forced in items:
        if t < lo:
            continue
        typ = TR_ORDER[len(P.transitions) % len(TR_ORDER)]
        D = TR_FRAMES[typ]
        if t + D / 2.0 / fpsf > cta0 + 0.12 or t > P.speech_end - 0.3:
            continue
        count += 1
        prevD = P.transitions[-1]['D'] if P.transitions else 0
        if (t - last) * fpsf < (prevD + D) / 2.0 + 2:
            continue
        if forced:                                         # v8h: only at B-roll in / out; other cuts are clean
            P.transitions.append(dict(t=t, f=int(math.ceil(t * fpsf - 1e-6)), type=typ, D=D, why=why,
                                      dir=1 if len(P.transitions) % 2 == 0 else -1))
            if not forced:
                pi ^= 1
            count, last = 0, t
    return P.transitions


_LEAK = {}


def leak_layer(p):
    """warm light-leak band at sweep position p (0..1): (H, W, 3) BGR float 0..1 alpha-like intensity."""
    key = round(p, 3)
    if key in _LEAK:
        return _LEAK[key]
    sw, sh = W // 4, H // 4
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    xc = (-0.30 + 1.60 * p) * sw - 0.35 * (yy - sh / 2.0)
    band = np.exp(-0.5 * ((xx - xc) / (0.20 * sw)) ** 2)
    glow = np.exp(-0.5 * ((xx - xc) / (0.55 * sw)) ** 2) * 0.35
    a = np.clip(band + glow, 0, 1)
    col = np.array([150, 205, 255], np.float32) / 255.0             # warm peach (BGR)
    lay = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * col
    _LEAK[key] = lay.astype(np.float32)
    return _LEAK[key]


def apply_transition(P, img, fi, stats=None):
    """v8h: a soft crossfade over 4 frames from the last frame before the cut - no zoom blur, no whip blur, no
    light-leak flash (his face stays sharp)."""
    for tr in getattr(P, 'transitions', []):
        if fi == tr['f'] - 1:
            P.xf_hold = img.copy()
        d = fi - tr['f']
        if 0 <= d < tr['D'] and getattr(P, 'xf_hold', None) is not None:
            a = (d + 1) / float(tr['D'] + 1)
            if stats is not None:
                stats.setdefault('tr_frames', []).append((fi, tr['type'], round(a, 2)))
            img = cv2.addWeighted(P.xf_hold, 1 - a, img, a, 0)
    return img


def plan_impacts(P):
    """camera shake + soft hit on the big word(s) and on the key line (never in the call to action)."""
    P.impacts = []
    if not P.opt.impact or not P.words:
        return []
    fpsf = float(P.fps)
    cta0 = min(cta_start(P), P.speech_end)
    lo = P.hook_t1 + 0.2 if P.hook_on else 0.5
    cands = [(b['t0'] + 0.05, 'big word "%s"' % b['text']) for b in P.bigwords]
    key = next((z for z in P.zones if z['level'] == 'KEY'), None)
    if key is not None and P.key_sent is not None:
        w0 = P.words[P.sents[P.key_sent][0]]
        cands.append((max(key['t0'], w0['so'] - 0.03), 'key line "%s ..."' % ' '.join(
            P.words[k]['w'] for k in P.sents[P.key_sent][:4])))
    for t, why in sorted(cands):
        if t < lo or t >= cta0 or broll_at(P, t) or any(abs(t - o['t']) < 0.6 for o in P.impacts):
            continue
        P.impacts.append(dict(t=t, f=int(round(t * fpsf)), why=why))
    return P.impacts


def shake_offset(P, fi):
    dx = dy = 0.0
    for im in getattr(P, 'impacts', []):
        k = fi - im['f']
        if 0 <= k < SHAKE_F:
            d = (1 - k / float(SHAKE_F)) ** 1.5
            ang = 1.1 + 2.4 * k
            dx += SHAKE_PX * d * math.cos(ang)
            dy += SHAKE_PX * d * math.sin(ang)
    m = math.hypot(dx, dy)
    if m > SHAKE_PX:
        dx, dy = dx * SHAKE_PX / m, dy * SHAKE_PX / m
    return dx, dy


def apply_shake(P, img, fi, stats=None):
    dx, dy = shake_offset(P, fi)
    if abs(dx) < 0.05 and abs(dy) < 0.05:
        return img
    if stats is not None:
        stats.setdefault('shake', []).append((fi, round(math.hypot(dx, dy), 2)))
    M = np.array([[1, 0, dx], [0, 1, dy]], np.float32)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)


def pace_events(P, final=False):
    ev = [(0.0, 'hook')] + ([(P.hook_t1, 'hook out + reframe')] if getattr(P, 'hook_on', False) else [])
    ev += [(z['t0'], 'cut') for zp, z in zip(P.zones[:-1], P.zones[1:]) if abs(zp['z'] - z['z']) > 1e-3]
    for b in getattr(P, 'broll', []):
        ev += [(b['t0'], 'B-roll in'), (b['t1'], 'B-roll out')]
    ev += [(g['t0'], 'visual') for g in getattr(P, 'visuals', [])]
    ev += [(b['t0'], 'big word') for b in getattr(P, 'bigwords', [])]
    ev += gfx_events(P)                                                   # v8
    ev += v9_events(P)                                                    # v9 explainer parts, verdicts, stamps
    if final:
        ev += [(tr['t'], 'transition') for tr in getattr(P, 'transitions', [])]
        ev += [(im['t'], 'impact') for im in getattr(P, 'impacts', [])]
    return sorted(ev)


def pace_gaps(P, final=False):
    end = min(cta_start(P), P.speech_end)
    if getattr(P, 'exp_on', False):                                       # v9: the whole reel, call to action too
        end = P.speech_end
    ts = sorted(set([round(t, 3) for t, _ in pace_events(P, final) if 0 <= t <= end] + [0.0, round(end, 3)]))
    return [(round(b - a, 2), a, b) for a, b in zip(ts[:-1], ts[1:])], end


def _edge_face(P, t, span=2.0):
    """v8g: his face is near the frame edge around t (gfx_limit_zones would cancel a punch-in there)."""
    fs = P.track.span(P.tl.o2s(t), P.tl.o2s(min(P.tl.dur - 1e-3, t + span)))
    return any(f['x'] < EDGE5 * W or f['x'] + f['w'] > (1 - EDGE5) * W for f in fs)


def plan_pace(P):
    """fill every stretch > 2.5 s without a change with a punch-in cut (alternate framing) at a word start.
    Never in the hook, a B-roll, a spoken visual, a big word or the call to action."""
    P.pace_added = []
    if not P.opt.pace or not P.words or P.ctype == 'WALKTHROUGH':
        return []
    lv = levels_of(P)
    fpsf = float(P.fps)
    hook_end = (P.hook_t1 + HOOK_EASE / fpsf + 0.2) if P.hook_on else 1.6
    if getattr(P, 'title', None) is not None or getattr(P, 'title_text', None):
        hook_end = max(hook_end, TITLE_T1 + 0.1)                          # v9: not under the selfie cover title
    busy = [(g['t0'] - 0.15, g['t1'] + 0.15) for g in P.visuals] + \
           [(b['t0'] - 0.15, b['t1'] + 0.15) for b in P.bigwords] + \
           [(b['t0'] - 0.3, b['t1'] + 0.3) for b in P.broll] + \
           [(c['t0'] - 0.3, c['t1'] + 0.3) for c in getattr(P, 'gfx_cards', [])] + \
           exp_busy(P, 0.15)                                              # v8: no punch-in under a card / v9 explainer
    for _ in range(40):
        gaps, end = pace_gaps(P)
        gaps = [g for g in gaps if g[0] > PACE_MAX + 1e-6]
        if not gaps:
            break
        done = False
        for g, a, b in sorted(gaps, reverse=True):
            n = int(math.ceil(g / 2.0))
            target = a + g / n
            opts = [w['so'] - 0.03 for w in P.words
                    if a + 0.9 < w['so'] - 0.03 < b - 0.9 and w['so'] > hook_end
                    and not any(x0 <= w['so'] <= x1 for x0, x1 in busy)
                    and not (getattr(P, 'gfx_on', False) and _edge_face(P, w['so'] - 0.03))]   # v8g: no zoom there
            for c in sorted(opts, key=lambda c: abs(c - target)):
                k = next((i for i, z in enumerate(P.zones) if z['t0'] < c < z['t1']), None)
                if k is None:
                    continue
                z = P.zones[k]
                nxt = P.zones[k + 1]['z'] if k + 1 < len(P.zones) else None
                choice = [(nm, lv[nm]) for nm in ('TIGHT', 'WIDE', 'FIRST', 'KEY')
                          if abs(lv[nm] - z['z']) > 0.03 and (nxt is None or abs(lv[nm] - nxt) > 0.03)]
                if not choice:
                    continue
                nm, zz = choice[0]
                nz = dict(z, t0=c, level='PACE' if nm == 'FIRST' else nm, z=zz)
                z['t1'] = c
                P.zones.insert(k + 1, nz)
                P.pace_added.append((round(c, 2), round(zz * 100)))
                done = True
                break
            if done:
                break
        if not done:
            break
    refresh_crops(P)
    v9_pace_fill(P)                                        # v9: a framing change as an explainer leaves
    gl, _ = pace_gaps(P)                                   # v8h: what is still too long, and why
    P.pace_blocked = [(a, b) for g, a, b in gl if g > PACE_MAX + 0.05]
    return P.pace_added


def warp(frame, M):
    out = cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    band = int(math.ceil(M[1, 2])) if M[1, 2] > 0.5 else 0
    if band > 0:                         # synthetic headroom: soft, darkened reflection
        e = min(H, band + 24)
        top = cv2.GaussianBlur(out[:e], (0, 0), 22)
        top = (top.astype(np.float32) * 0.85)
        a = np.ones((e, 1, 1), np.float32)
        a[band:] = np.linspace(1, 0, e - band)[:, None, None]
        out[:e] = (top * a + out[:e].astype(np.float32) * (1 - a)).astype(np.uint8)
    return out


# ------------------------------------------------------------------ 10. end card (animated)
def best_headshot(P, upright):
    best, bs = None, -1
    for s in P.samples:
        f = s['face']
        if not f or not f.get('lm'):
            continue
        (rx, ry), (lx, ly), (nx, _) = f["lm"][0], f["lm"][1], f["lm"][2]
        d = math.hypot(lx - rx, ly - ry) + 1e-3
        frontal = max(0.0, 1 - abs(nx - (rx + lx) / 2) / d * 2.5) * max(0.0, 1 - abs(ly - ry) / d * 3)
        score = f['score'] * frontal * math.sqrt(s['sharp'] + 1) * math.sqrt(f['h'])
        if score > bs:
            best, bs = s, score
    if best is None:
        cand = [s for s in P.samples if s['face']]
        if not cand:
            return None
        best = max(cand, key=lambda s: s['face']['h'])
    fr = grab(upright, best['t'])
    f = best['face']
    cx, cy = f['x'] + f['w'] / 2, f['y'] + f['h'] * 0.48
    side = max(f['w'], f['h']) * 1.75
    x0, y0 = int(clamp(cx - side / 2, 0, W - side)), int(clamp(cy - side / 2, 0, H - side))
    crop = fr[y0:y0 + int(side), x0:x0 + int(side)]
    lut, vig = P.grade
    crop = cv2.LUT(crop, lut)
    return Image.fromarray(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)), best['t']


def _layer(draw_fn):
    S = 2
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    draw_fn(lay, ImageDraw.Draw(lay), S)
    lay = lay.resize((W, H), Image.LANCZOS)
    bb = lay.getbbox()
    if not bb:
        return None, 0, 0
    crop = lay.crop(bb)
    return pil_to_pm(crop), bb[0], bb[1]


def make_end_card(P, last_frame, headshot):
    """v1 end card content, split into layers for the animation. Returns (bg, layers, rects)."""
    # v8c: the real last frame, not blurred - darkened with a soft gradient so logo, name and phone read
    gy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    dark = 0.25 + 0.55 * np.clip((gy - 0.45) / 0.30, 0, 1) ** 1.1
    base = (last_frame.astype(np.float32) * (1 - dark) + np.array(NAVY[::-1], np.float32) * dark * 0.35)
    base = base.clip(0, 255).astype(np.uint8)
    fxb, fblk = FONTS['xb'], FONTS['blk']
    rects, layers = {}, {}
    # v8g: the bar ends before Instagram's right 12 %; the block is centred on the bar (a little left of centre)
    bar_x0, bar_x1 = int(0.04 * W), int(IG_RIGHT * W - 16)
    bar_cy, bar_h = int(0.615 * H), 128
    circ_d, ring = 220, 6
    cx = (bar_x0 + bar_x1) // 2
    R = circ_d // 2

    def shadow_text(d, xy, text, fnt, fill, sh):
        d.text((xy[0] + sh[0], xy[1] + sh[1]), text, font=fnt, fill=sh[2], anchor='mm')
        d.text(xy, text, font=fnt, fill=fill, anchor='mm')

    def fit(txt, a, b, S):
        em = 52
        while em > 26:
            fnt = ImageFont.truetype(fxb, em * S)
            if fnt.getlength(txt) / S <= (b - a):
                return fnt
            em -= 2
        return ImageFont.truetype(fxb, 26 * S)

    inner_l = (bar_x0 + 22, cx - circ_d // 2 - ring - 14)
    inner_r = (cx + circ_d // 2 + ring + 14, bar_x1 - 22)

    def blue(lay, d, S):
        d.rounded_rectangle([bar_x0 * S, (bar_cy - bar_h // 2) * S, cx * S, (bar_cy + bar_h // 2) * S], 26 * S,
                            fill=BLUE + (255,), corners=(True, False, False, True))
        shadow_text(d, (((inner_l[0] + inner_l[1]) / 2) * S, bar_cy * S), NAME, fit(NAME, *inner_l, S),
                    WHITE + (255,), (0, 2 * S, (0, 0, 0, 70)))

    def orange(lay, d, S):
        d.rounded_rectangle([cx * S, (bar_cy - bar_h // 2) * S, bar_x1 * S, (bar_cy + bar_h // 2) * S], 26 * S,
                            fill=ORANGE + (255,), corners=(False, True, True, False))
        shadow_text(d, (((inner_r[0] + inner_r[1]) / 2) * S, bar_cy * S), PHONE, fit(PHONE, *inner_r, S),
                    WHITE + (255,), (0, 2 * S, (0, 0, 0, 70)))

    def head(lay, d, S):
        d.ellipse([(cx - R - ring) * S, (bar_cy - R - ring) * S, (cx + R + ring) * S, (bar_cy + R + ring) * S],
                  fill=WHITE + (255,))
        if headshot is not None:
            hs = headshot.resize((circ_d * S, circ_d * S), Image.LANCZOS).convert('RGBA')
            m = Image.new('L', (circ_d * S, circ_d * S), 0)
            ImageDraw.Draw(m).ellipse([0, 0, circ_d * S - 1, circ_d * S - 1], fill=255)
            lay.paste(hs, ((cx - R) * S, (bar_cy - R) * S), m)
        else:
            d.ellipse([(cx - R) * S, (bar_cy - R) * S, (cx + R) * S, (bar_cy + R) * S], fill=NAVY + (255,))

    tag_cy = bar_cy - R - ring - 64

    def tagline(lay, d, S):
        ft = ImageFont.truetype(fxb, 46 * S)
        shadow_text(d, (cx * S, tag_cy * S), TAGLINE, ft, WHITE + (255,), (0, 3 * S, (0, 0, 0, 120)))

    fb = ImageFont.truetype(fblk, 74)
    bw = fb.getlength(BRAND) + 2 * 46
    bh = 112
    pill_cy = tag_cy - 52 - bh // 2 - 8

    def brand(lay, d, S):
        fbs = ImageFont.truetype(fblk, 74 * S)
        d.rounded_rectangle([(cx - bw / 2) * S, (pill_cy - bh / 2) * S, (cx + bw / 2) * S, (pill_cy + bh / 2) * S],
                            bh // 2 * S, fill=WARM + (255,))
        d.text((cx * S, (pill_cy - 4) * S), BRAND, font=fbs, fill=NAVY + (255,), anchor='mm')

    for name, fn in (('brand', brand), ('tagline', tagline), ('blue', blue), ('orange', orange), ('headshot', head)):
        layers[name] = _layer(fn)
    tw_ = ImageFont.truetype(fxb, 46).getlength(TAGLINE)
    rects['bar'] = (bar_x0, bar_cy - bar_h // 2, bar_x1, bar_cy + bar_h // 2)
    rects['headshot'] = (cx - R - ring, bar_cy - R - ring, cx + R + ring, bar_cy + R + ring)
    rects['tagline'] = (cx - tw_ / 2, tag_cy - 30, cx + tw_ / 2, tag_cy + 30)
    rects['brand'] = (cx - bw / 2, pill_cy - bh / 2, cx + bw / 2, pill_cy + bh / 2)
    # v8g: the whole block below his face (logo and text never over it, 3 % gap) and above IG's bottom 15 %;
    # if it does not fit there it is scaled down (not below 60 %) around its centre line
    top_ = min(r[1] for r in rects.values())
    bot_ = max(r[3] for r in rects.values())
    fb_ = getattr(P, 'end_face_bottom', None)
    want = max(0.62 * H, (fb_ + 0.03 * H) if fb_ else 0)
    lim = IG_BOTTOM * H - 6
    k = clamp((lim - want) / float(bot_ - top_), 0.6, 1.0)
    if k < 0.999:
        for k_ in list(layers):
            spr_, x_, y_ = layers[k_]
            if spr_ is None:
                continue
            hh_, ww_ = spr_.shape[:2]
            spr2 = cv2.resize(spr_, (max(1, int(round(ww_ * k))), max(1, int(round(hh_ * k)))),
                              interpolation=cv2.INTER_AREA)
            layers[k_] = (spr2, cx + (x_ - cx) * k, top_ + (y_ - top_) * k)
        for k_ in list(rects):
            r = rects[k_]
            rects[k_] = (cx + (r[0] - cx) * k, top_ + (r[1] - top_) * k, cx + (r[2] - cx) * k, top_ + (r[3] - top_) * k)
        bot_ = top_ + (bot_ - top_) * k
    off = clamp(want - top_, -top_ + TOP_SAFE, lim - bot_)
    for k_ in list(layers):
        spr_, x_, y_ = layers[k_]
        layers[k_] = (spr_, x_, y_ + off)
    for k_ in list(rects):
        r = rects[k_]
        rects[k_] = (r[0], r[1] + off, r[2], r[3] + off)
    P.end_scale = k
    return base, layers, rects


END_ANIM = [  # layer, start (s), duration (s), kind  - ease-out, no bounce
    ('brand', 0.00, 0.35, 'drop'), ('tagline', 0.15, 0.35, 'fade'), ('blue', 0.30, 0.40, 'left'),
    ('orange', 0.30, 0.40, 'right'), ('headshot', 0.45, 0.35, 'pop')]


def end_card_frame(P, u, last, bg, layers, bl, animate=True):
    a_bg = min(1.0, (u + 1.0 / float(P.fps)) / END_FADE)
    fr = bg.copy() if a_bg >= 1 else cv2.addWeighted(last, 1 - a_bg, bg, a_bg, 0)
    for name, st, du, kind in END_ANIM:
        spr, x, y = layers[name]
        if spr is None:
            continue
        a = ease_out((u - st) / du) if animate else 1.0
        if a <= 0:
            continue
        h, w = spr.shape[:2]
        if kind == 'drop':
            bl.blit(fr, spr, x, y - 140 * (1 - a), min(1.0, a * 1.6), 'end')
        elif kind == 'fade':
            bl.blit(fr, spr, x, y, a, 'end')
        elif kind == 'left':
            bl.blit(fr, spr, x - (x + w) * (1 - a), y, min(1.0, a * 2), 'end')
        elif kind == 'right':
            bl.blit(fr, spr, x + (W - x) * (1 - a), y, min(1.0, a * 2), 'end')
        elif kind == 'pop':
            bl.blit_scaled(fr, spr, x + w / 2, y + h / 2, 0.55 + 0.45 * a, min(1.0, a * 1.5), 'end')
    return fr


# ------------------------------------------------------------------ overlays per frame
def draw_progress(P, fr, t):
    if not P.opt.progress:
        return
    p = clamp(t / max(1e-3, P.card_t0), 0, 1)
    x1 = int(round(W * p))
    if x1 > 0:
        reg = fr[0:6, 0:x1].astype(np.float32)
        fr[0:6, 0:x1] = (reg * 0.0 + np.array(ORANGE[::-1], np.float32)).astype(np.uint8)


def load_photo_card(P, g):
    if 'card_img' in g:
        return
    src = cv2.imread(g['photo']['file'])
    if src is None:
        g['card_img'] = None
        return
    g['card_img'] = src
    lab = g['photo']['label'].upper()
    pe = 34
    pw = int(tw('blk', lab, pe) + 44)
    ph = int(cap_h('blk', pe) + 28)
    pimg = Image.new('RGBA', (pw, ph), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pimg)
    pd.rounded_rectangle([0, 0, pw - 1, ph - 1], ph // 2, fill=ORANGE + (255,))
    pd.text((pw / 2, ph / 2 + cap_h('blk', pe) / 2), lab, font=font('blk', pe), fill=WHITE, anchor='ms')
    g['label_spr'] = pil_to_pm(pimg)
    m = Image.new('L', (g['w'], g['h']), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, g['w'] - 1, g['h'] - 1], 36, fill=255)
    g['card_mask'] = np.asarray(m, np.float32)[..., None] / 255.0
    sh = Image.new('L', (g['w'] + 80, g['h'] + 80), 0)
    ImageDraw.Draw(sh).rounded_rectangle([40, 48, 40 + g['w'], 48 + g['h']], 36, fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    sa = np.asarray(sh, np.float32)[..., None] / 255.0
    g['shadow_spr'] = np.concatenate([np.zeros(sa.shape[:2] + (3,), np.float32), sa], -1)


def draw_photo(P, fr, t, g, bl, out_a):
    load_photo_card(P, g)
    if g['card_img'] is None:
        return
    fpsf = float(P.fps)
    f = (t - g['t0']) * fpsf
    a = ease_out(f / 6.0) * out_a
    dy = -30 * (1 - ease_out(f / 6.0))
    u = (t - g['t0']) / max(0.1, g['t1'] - g['t0'])
    z = 1.0 + 0.07 * u                                                     # slow zoom
    src = g['card_img']
    sh, sw = src.shape[:2]
    ar = g['w'] / float(g['h'])
    cw, chh = (sh * ar, sh) if sw / float(sh) > ar else (sw, sw / ar)
    cw, chh = cw / z, chh / z
    x0, y0 = (sw - cw) / 2, (sh - chh) / 2
    crop = src[int(y0):int(y0 + chh), int(x0):int(x0 + cw)]
    img = cv2.resize(crop, (g['w'], g['h']), interpolation=cv2.INTER_AREA).astype(np.float32)
    lut, vig = P.grade
    m = g['card_mask']
    spr = np.concatenate([img * m, m], -1)
    x, y = g['rect'][0], g['rect'][1] + dy
    bl.blit(fr, g['shadow_spr'], x - 40, y - 40, a, 'visual')
    border = np.zeros((g['h'] + 12, g['w'] + 12, 4), np.float32)
    bm = Image.new('L', (g['w'] + 12, g['h'] + 12), 0)
    ImageDraw.Draw(bm).rounded_rectangle([0, 0, g['w'] + 11, g['h'] + 11], 42, fill=255)
    bma = np.asarray(bm, np.float32)[..., None] / 255.0
    border[..., :3] = 255 * bma
    border[..., 3:] = bma
    bl.blit(fr, border, x - 6, y - 6, a, 'visual')
    bl.blit(fr, spr, x, y, a, 'visual')
    ls = g['label_spr']
    bl.blit(fr, ls, x + 28, y + g['h'] - ls.shape[0] - 26, a, 'visual')


def draw_bigword(P, fr, t, bl):
    fpsf = float(P.fps)
    for b in P.bigwords:
        if b['t0'] <= t < b['t1']:
            f = (t - b['t0']) * fpsf
            if f < 3:
                s = 1.35 - 0.40 * ease_out(f / 3.0)
            elif f < 6:
                s = 0.95 + 0.05 * ease_io((f - 3) / 3.0)
            else:
                s = 1.0 + 0.015 * (t - b['t0'] - 6 / fpsf)
            a = clamp(f / 2.0, 0, 1) * clamp((b['t1'] - t) * fpsf / 3.0, 0, 1)
            spr, inf = b['sprite']
            h, w = spr.shape[:2]
            cy = b['cy']
            bl.blit_scaled(fr, spr, b['cx'] + (w / 2 - inf['cap_x0'] - inf['text_w'] / 2),
                           cy + (h / 2 - inf['cap_y0'] - inf['cap_h'] / 2), s, a, 'bigword')
            return True
    return False


def draw_caption(P, fr, t, bl, stats):
    fpsf = float(P.fps)
    for ci, c in enumerate(P.caps):
        if not (c['t0'] <= t < c['t1']):
            continue
        if 'boxed' not in c:                                               # bright / busy background -> Navy box
            x0, y0, x1, y1 = [int(v) for v in c['box_rect']]
            reg = fr[max(0, y0 - 10):y1 + 10, max(0, x0 - 10):x1 + 10]
            g = cv2.cvtColor(reg, cv2.COLOR_BGR2GRAY)
            c['bg_lum'] = float((g > 170).mean())
            c['bg_edges'] = float((cv2.Canny(g, 80, 160) > 0).mean())
            c['boxed'] = c['bg_lum'] > 0.12 or c['bg_edges'] > 0.07 or broll_overlaps(P, c['t0'], c['t1'])
        if (P.opt.kinetic_captions and P.opt.big_captions) or len(c.get('rows') or [1]) > 1:   # v7 pop / v8b 2 rows
            draw_caption_kinetic(P, fr, t, bl, c)
            stats['cap_frames'] += 1
            return
        j = 0
        for k, q in enumerate(c['words']):
            if t >= P.words[q]['so'] - 1e-3:
                j = k
        spr, inf = caption_sprite(P, c, j)
        f = (t - c['t0']) * fpsf
        if not P.opt.big_captions:
            s = 0.9 + 0.1 * ease_out(f / 4.0)
        elif f < 3:
            s = 0.85 + 0.20 * ease_out(f / 3.0)
        elif f < 6:
            s = 1.05 - 0.05 * ease_io((f - 3) / 3.0)
        else:
            s = 1.0
        h, w = spr.shape[:2]
        ox = w / 2 - inf['cap_x0'] - inf['text_w'] / 2
        cap_mid = inf['cap_y0'] + inf['cap_h'] / 2
        cym = c['cy'] - 0.08 * c['em']
        bl.blit_scaled(fr, spr, c['cx'] + ox * s, cym + (h / 2 - cap_mid) * s, s, 1.0, 'caption')
        stats['cap_frames'] += 1
        return


def gfx_caption(P, img, t, bl, stats):
    """v8b: under a photo card the caption sits in the navy strip under the card; hidden during the 5-frame slide."""
    if any(a_ <= t < b_ for a_, b_ in getattr(P, 'cap_pause', [])):
        return                                       # v9c: the captions pause for the map card (selfie)
    mode = gfx_cap_mode(P, t) if getattr(P, 'gfx_on', False) else None
    if mode == 'hide':
        return
    ti = getattr(P, 'title', None)
    if ti is not None and ti['where'] == 'chest' and t < TITLE_T1 + 4.0 / float(P.fps):
        return                                       # v8i: the selfie cover title takes the caption's place (2.2 s)
    c = next((c for c in P.caps if c['t0'] <= t < c['t1']), None)
    if c is None or mode is None:
        draw_caption(P, img, t, bl, stats)
        if c is not None:
            stats.setdefault('cap_draw', []).append((t, c['box_rect']))
        return
    skey = (round(mode[1]), round(mode[2]))
    strips = (c.get('_strip') or {}).get(skey)
    if strips is None:                                  # v8h: the caption is a title tab ON the card's top edge;
        words = list(c['words'])                        # a phrase too long for one row adds its 2nd row INSIDE
        maxw = mode[3] - 52                             # the card (downward - never toward his face)
        em = max(60, min(c['em'], CARD_CAP_EM))
        while em > 60 and cap_row_w(P, words, em) > maxw:
            em -= 2
        rows = [words]
        if cap_row_w(P, words, em) > maxw and len(words) > 1:
            best = None
            for k in range(1, len(words)):
                r1, r2 = words[:k], words[k:]
                dw1, dw2 = sum(cap_dw(P, q) for q in r1), sum(cap_dw(P, q) for q in r2)
                wmax = max(cap_row_w(P, r1, em), cap_row_w(P, r2, em))
                sc = (0 if wmax <= maxw else 1000 + wmax) + (50 if min(dw1, dw2) < 2 else 0) + abs(dw1 - dw2)
                if (words[k - 1], words[k]) in getattr(P, 'cap_keep', set()):
                    sc += 500
                if best is None or sc < best[0]:
                    best = (sc, [r1, r2])
            rows = best[1]
        w = max(cap_row_w(P, r, em) for r in rows)
        ch = cap_h('blk', em)
        lh = ch + 0.42 * em
        hbox1 = ch + 0.22 * em + 32
        cy0, cx = mode[1], mode[2]
        cy = cy0 + (len(rows) - 1) * lh / 2.0
        c2 = dict(c, em=em, rows=rows, words=words, txts=list(c['txts']), w=w, cx=cx, cy=cy, line_h=lh, boxed=True,
                  tab=True, box_rect=(cx - w / 2 - 26, cy0 - hbox1 / 2, cx + w / 2 + 26,
                                      cy0 + hbox1 / 2 + (len(rows) - 1) * lh), pad=(26, 16))
        c2.pop('kc', None)
        strips = [c2]
        if os.environ.get('NR_TAB_DEBUG'):
            log('      tab rows: %s | keep %s' % (' / '.join(' '.join(P.words[q]['w'] for q in r) for r in rows),
                                                [k_ for k_ in getattr(P, 'cap_keep', set()) if k_[0] in words]))
        c.setdefault('_strip', {})[skey] = strips
    c2 = strips[0]
    for cc in strips:
        if t >= P.words[cc['words'][0]]['so'] - 1e-3:
            c2 = cc
    draw_caption_kinetic(P, img, t, bl, c2)
    stats['cap_frames'] += 1
    stats.setdefault('cap_draw', []).append((t, c2['box_rect']))
    stats.setdefault('tab_draw', []).append((t, c2['box_rect']))


def kc_assets(P, c):
    boxed = bool(c.get('boxed'))
    if c.get('kc') and c['kc'][0] == boxed:
        return c['kc'][1]
    em = c['em']
    f = font('blk', em)
    words = []
    rows = c.get('rows') or [list(c['words'])]
    rowof = {}
    for r, rw in enumerate(rows):
        for q in rw:
            rowof[q] = r
    for k, tx in enumerate(c['txts']):
        r = rowof.get(c['words'][k], 0)
        ks = [kk for kk in range(len(c['txts'])) if rowof.get(c['words'][kk], 0) == r and kk < k]
        prev = [c['txts'][kk] for kk in ks]
        xl = f.getlength(' '.join(prev) + (' ' if prev else '')) + len(prev) * KC_GAP * em
        words.append(dict(xl=xl, w=f.getlength(tx), row=r, roww=cap_row_w(P, rows[r], em),
                          white=text_sprite([(tx, WHITE)], 'blk', em, shadow=(0, 5, 9, 0.62, BLACK)),
                          orange=text_sprite([(tx, ORANGE)], 'blk', em, shadow=(0, 5, 9, 0.62, BLACK))))
    c['kc'] = (boxed, dict(words=words, box={} if boxed else None))
    return c['kc'][1]


def kc_box(A, c, bw):
    """Navy 70 % box of width bw (cached in 6 px steps) - it grows with the words that are already shown.
    v8g: on a card it is the card's title tab - navy 94 %, an orange line along its bottom edge."""
    bw = int(math.ceil(bw / 6.0) * 6)
    if bw not in A['box']:
        em = c['em']
        bh = cap_h('blk', em) + 2 * c['pad'][1] + 0.10 * em
        img = Image.new('RGBA', (bw + 2, int(bh) + 2), (0, 0, 0, 0))
        dd = ImageDraw.Draw(img)
        dd.rounded_rectangle([0, 0, bw, bh], 14, fill=NAVY + (int(255 * (0.94 if c.get('tab') else 0.70)),))
        if c.get('tab'):
            dd.rectangle([14, bh - 5, bw - 14, bh - 1], fill=ORANGE + (255,))
        A['box'][bw] = pil_to_pm(img)
    return A['box'][bw]


def draw_caption_kinetic(P, fr, t, bl, c):
    """v7: every word pops in on its word (90 -> 108 %), the active word stays Orange at 108 %, then settles 100 %."""
    A = kc_assets(P, c)
    fpsf = float(P.fps)
    em = c['em']
    ch = cap_h('blk', em)
    cym = c['cy'] - 0.08 * em
    X0 = c['cx'] - c['w'] / 2.0
    started = [k for k, q in enumerate(c['words']) if t >= P.words[q]['so'] - 1e-3] or [0]
    j = started[-1]
    nr = len(c.get('rows') or [1])
    if A['box'] is not None and nr > 1:                 # v8c: 2 rows - the box covers only the words shown so far
        x0s, x1s, rmax = [], [], 0
        for k in started:
            wd = A['words'][k]
            rx0 = c['cx'] - wd['roww'] / 2.0
            x0s.append(rx0 + wd['xl'])
            x1s.append(rx0 + wd['xl'] + wd['w'] * 1.04)
            rmax = max(rmax, wd['row'])
        px, py = c['pad']
        bx0, bx1 = min(x0s) - px, max(x1s) + px
        top_ = cym - (nr - 1) / 2.0 * c['line_h'] - ch / 2.0 - py
        bot_ = cym + (rmax - (nr - 1) / 2.0) * c['line_h'] + ch / 2.0 + py + 0.10 * em
        key = ('g', int(round((bx1 - bx0) / 6.0)), int(round(bot_ - top_)))
        if key not in A['box']:
            bw_, bh = key[1] * 6, key[2]
            img_ = Image.new('RGBA', (int(bw_) + 2, int(bh) + 2), (0, 0, 0, 0))
            ImageDraw.Draw(img_).rounded_rectangle([0, 0, bw_, bh], 14, fill=NAVY + (int(255 * 0.70),))
            A['box'][key] = pil_to_pm(img_)
        box = A['box'][key]
        bl.blit_scaled(fr, box, (bx0 + bx1) / 2.0, (top_ + bot_) / 2.0, 1.0, 1.0, 'caption')
    elif A['box'] is not None:
        f0 = (t - c['t0']) * fpsf
        s = 0.90 + 0.10 * ease_out((f0 + 1) / 4.0)
        bx0 = c['box_rect'][0]
        wj = A['words'][j]
        fj = (t - max(c['t0'], P.words[c['words'][j]]['so'])) * fpsf
        prev_r = (A['words'][j - 1]['xl'] + A['words'][j - 1]['w']) if j else 0.0
        right = prev_r + (wj['xl'] + wj['w'] * 1.04 - prev_r) * ease_out((fj + 1) / 3.0)
        bw = (X0 + right + c['pad'][0]) - bx0
        box = kc_box(A, c, bw)
        by0 = cym - ch / 2.0 - c['pad'][1]
        bh, bww = box.shape[:2]
        bl.blit_scaled(fr, box, bx0 + bww / 2.0, by0 + bh / 2.0, s, 1.0, 'caption')
    for k in started:
        q = c['words'][k]
        ts = max(c['t0'], P.words[q]['so'])
        f = (t - ts) * fpsf
        if k == j:
            s = 0.90 + 0.18 * ease_out((f + 1) / 3.0) if f < 2 else 1.08
            spr, inf = A['words'][k]['orange']
        else:
            tn = max(c['t0'], P.words[c['words'][k + 1]]['so'])
            s = 1.08 - 0.08 * ease_io(((t - tn) * fpsf + 1) / 3.0)
            spr, inf = A['words'][k]['white']
        wd = A['words'][k]
        rx0 = c['cx'] - wd['roww'] / 2.0 if nr > 1 else X0
        ry = cym + (wd['row'] - (nr - 1) / 2.0) * c.get('line_h', 0)
        wc = rx0 + wd['xl'] + wd['w'] / 2.0
        h, w = spr.shape[:2]
        ox, oy = w / 2.0 - inf['cap_x0'] - inf['text_w'] / 2.0, h / 2.0 - inf['cap_y0'] - inf['cap_h'] / 2.0
        bl.blit_scaled(fr, spr, wc + ox * s, ry + oy * s, s, 1.0, 'caption')


# ------------------------------------------------------------------ v6: SHOW THE HOME WHILE HE TALKS (B-roll)
SHOT_LABELS = ['drone', 'front', 'street', 'living', 'kitchen', 'dining', 'bedroom', 'bathroom', 'laundry', 'pool',
               'outdoor', 'garage/shed', 'gym', 'hallway']           # v7: a shed is garage/shed, never gym
LABEL_ALIAS = {'garage': 'garage/shed', 'shed': 'garage/shed', 'carport': 'garage/shed', 'laundry room': 'laundry'}
# spoken word(s) -> allowed shot labels (in order of preference), priority (0 = most specific)
BROLL_MAP = [
    (['swimming pool', 'pool', 'pools'], ['pool'], 0),
    (['kitchen', 'kitchens'], ['kitchen'], 0),
    (['master bedroom', 'bedroom', 'bedrooms'], ['bedroom'], 0),
    (['bathroom', 'bathrooms', 'ensuite', 'en suite'], ['bathroom'], 0),
    (['laundry'], ['laundry'], 0),
    (['living room', 'living area', 'living', 'lounge', 'family room'], ['living'], 0),
    (['dining room', 'dining'], ['dining'], 0),
    (['backyard', 'back yard', 'yard', 'garden', 'gardens', 'alfresco', 'patio', 'outdoor area', 'outdoors',
      'outdoor', 'entertaining area'], ['outdoor'], 0),
    (['garage', 'shed', 'carport'], ['garage/shed'], 0),
    (['home gym', 'gym'], ['gym'], 0),
    (['hallway', 'hall'], ['hallway'], 0),
    (['street', 'neighbourhood', 'neighborhood'], ['street'], 0),
    (['aerial', 'drone'], ['drone'], 0),
    (['wellpresented', 'well presented', 'presenting', 'presented', 'presentation'], ['living', 'kitchen'], 1),
    (['buyers', 'buyer', 'inspection', 'inspections', 'open home'], ['front'], 2),
    (['your property', 'your home', 'property', 'properties', 'home', 'homes', 'house', 'houses'], ['drone', 'front'], 3),
]
BR_MIN, BR_MAX, BR_TARGET = 1.5, 3.0, 2.4      # each B-roll 1.5-3 s
BR_EVERY, BR_GAP = 3.0, 0.8                    # at most one every 3 s; >= 0.8 s of full-screen Umesh between
BR_MIN_SPEED = 0.7                             # a short shot may play slower (>= 70 % speed)
BR_PUSH = 0.06                                 # slow push-in inside each B-roll
BUB_D = int(round(0.32 * W))                   # Umesh bubble diameter (32 % of the width)
BUB_RING, BUB_X0 = 6, int(0.055 * W)
BUB_IN_F, BUB_OUT_F = 7, 4


def _ntok(t):
    return re.sub(r'[^a-z]', '', t.lower())


def detect_shots(path):
    """scene detection: HSV-histogram + pixel change per frame; transition frames (cuts, whips, dissolves) are
    grouped, shots are the steady parts between them (trimmed 0.12 s each side)."""
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    prev, diffs, n = None, [], 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        s = cv2.resize(f, (160, 90), interpolation=cv2.INTER_AREA)
        h = cv2.normalize(cv2.calcHist([cv2.cvtColor(s, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [16, 8, 8],
                                       [0, 180, 0, 256, 0, 256]), None).flatten()
        g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None:
            diffs.append((cv2.compareHist(prev[0], h, cv2.HISTCMP_BHATTACHARYYA), float(np.abs(g - prev[1]).mean())))
        else:
            diffs.append((0.0, 0.0))
        prev, n = (h, g), n + 1
    cap.release()
    trans = [i for i, (b, m) in enumerate(diffs) if b > 0.42 or m > 45]
    wins = []
    for i in trans:
        if wins and i - wins[-1][1] <= int(0.6 * fps):
            wins[-1][1] = i
        else:
            wins.append([i, i])
    edges = [(-1, -1)] + [tuple(w) for w in wins] + [(n, n)]
    shots, trim = [], int(round(0.12 * fps))
    for (a0, a1), (b0, b1) in zip(edges[:-1], edges[1:]):
        s0, s1 = a1 + 1 + (trim if a1 >= 0 else 0), b0 - (trim if b0 < n else 0)
        if (s1 - s0) / fps >= 0.6:
            shots.append(dict(id=len(shots) + 1, t0=round(s0 / fps, 2), t1=round(s1 / fps, 2), label='', use=True,
                              score=3, note=''))
    return shots, fps, n / fps


def load_shots(path, footage=None):
    d = json.load(open(path))
    shots = d['shots'] if isinstance(d, dict) else d
    foot = footage or (d.get('footage') if isinstance(d, dict) else None)
    if foot and not os.path.isabs(foot) and not os.path.exists(foot):
        foot = os.path.join(os.path.dirname(os.path.abspath(path)), foot)
    for s in shots:
        s['label'] = (s.get('label') or '').lower().strip()
        s['label'] = LABEL_ALIAS.get(s['label'], s['label'])
        if s['label'] and s['label'] not in SHOT_LABELS:
            raise SystemExit('shots.json: unknown label "%s" (use one of %s)' % (s['label'], ', '.join(SHOT_LABELS)))
        s.setdefault('use', True)
        s.setdefault('score', 3)
    return shots, foot


def shot_sheet(footage, shots, path, cols=4):
    """contact sheet: the middle frame of every shot, its number, label and time; dropped shots marked red.
    The white box shows the centred 9:16 crop used in the reel."""
    tw_, th_ = 420, 236
    rows = (len(shots) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (tw_ + 16) + 16, 90 + rows * (th_ + 70)), WARM)
    d = ImageDraw.Draw(sheet)
    d.text((16, 22), 'SHOT LIBRARY  -  %s  (%d shots, %d usable)' % (
        os.path.basename(footage), len(shots), sum(1 for s in shots if s['use'] and s['label'])),
        font=font('blk', 34), fill=NAVY)
    cap = cv2.VideoCapture(footage)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    for k, s in enumerate(shots):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round((s['t0'] + s['t1']) / 2 * fps)))
        ok, fr = cap.read()
        x, y = 16 + (k % cols) * (tw_ + 16), 90 + (k // cols) * (th_ + 70)
        if ok:
            im = cv2.resize(fr, (tw_, th_), interpolation=cv2.INTER_AREA)
            if not s['use']:
                im = (im.astype(np.float32) * 0.45).astype(np.uint8)
            pim = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
            sheet.paste(pim, (x, y))
            if s['use']:
                cw = th_ * 9 / 16.0
                d.rectangle([x + tw_ / 2 - cw / 2, y, x + tw_ / 2 + cw / 2, y + th_ - 1], outline=WHITE, width=2)
        ok_ = s['use'] and s['label']
        col = BLUE if ok_ else (200, 40, 40)
        lab = ('#%02d  %s' % (s['id'], s['label'].upper() if s['label'] else '?'))
        d.rounded_rectangle([x, y + th_ + 6, x + tw_, y + th_ + 60], 10, fill=col)
        d.text((x + 12, y + th_ + 12), lab, font=font('blk', 24), fill=WHITE)
        d.text((x + 12, y + th_ + 38), '%.2f-%.2fs (%.1fs)%s' % (s['t0'], s['t1'], s['t1'] - s['t0'],
                                                                ('  DROPPED: ' + s.get('note', '')[:30]) if not s['use']
                                                                else ('  ' + s.get('note', '')[:34] if s.get('note') else '')),
               font=font('xb', 16), fill=WHITE)
    cap.release()
    sheet.save(path, quality=90)
    return path


def broll_candidates(P):
    words = P.words
    toks = [_ntok(w['w']) for w in words]
    phr = []
    for ph_list, labels, prio in BROLL_MAP:
        for ph in ph_list:
            phr.append(([_ntok(p) for p in ph.split()], labels, prio))
    phr.sort(key=lambda x: -len(x[0]))
    out, k = [], 0
    while k < len(words):
        hit = next((p for p in phr if toks[k:k + len(p[0])] == p[0]), None)
        if hit is None:
            k += 1
            continue
        L = len(hit[0])
        out.append(dict(k0=k, k1=k + L - 1, t=words[k]['so'], labels=hit[1], prio=hit[2],
                        word=' '.join(words[q]['w'].strip(',.?!') for q in range(k, k + L))))
        k += L
    return out


def broll_forbidden(P):
    """intervals where Umesh must stay full-screen: hook (+glide), key line, call to action, end card."""
    iv = []
    if P.hook_on:
        iv.append((0.0, P.hook_t1 + HOOK_EASE / float(P.fps) + 0.05, 'hook'))
    else:
        iv.append((0.0, HOOK_T1, 'hook'))
    for z in P.zones:
        if z['level'] == 'KEY':
            iv.append((z['t0'], z['t1'], 'key line'))
    for s in P.sents:
        if CTA_RE.search(' '.join(P.words[k]['w'] for k in s)):
            iv.append((P.words[s[0]]['so'] - 0.1, P.speech_end, 'call to action'))
    iv.append((P.speech_end - 0.05, 1e9, 'end card'))
    return iv


def schedule_broll(P):
    P.broll, P.broll_log = [], []
    if not P.shots or not P.words or P.ctype == 'WALKTHROUGH':
        return []
    shots = [s for s in P.shots if s['use'] and s['label']]
    forb = broll_forbidden(P)
    P.broll_forb = forb
    cands = broll_candidates(P)
    chosen, used = [], set()
    word_ends = sorted(w['eo'] for w in P.words)
    for c in sorted(cands, key=lambda c: (c['prio'], c['t'])):
        t0 = max(0.0, c['t'] - 0.1)
        why = None
        blk = next((f for f in forb if f[0] - 1e-6 <= t0 < f[1]), None)
        if blk:
            why = 'in the %s' % blk[2]
        lim = min([f[0] for f in forb if f[0] > t0] + [P.speech_end - 0.05])
        for o in chosen:
            if abs(o['t0'] - t0) < BR_EVERY - 1e-6:
                why = why or '%.1fs after another B-roll (< %.0f s)' % (abs(o['t0'] - t0), BR_EVERY)
            if o['t0'] <= t0 < o['t1'] + BR_GAP:
                why = why or 'overlaps the B-roll at %.1fs' % o['t0']
            if o['t0'] > t0:
                lim = min(lim, o['t0'] - BR_GAP)
        if why is None and lim - t0 < BR_MIN - 1e-6:
            why = 'only %.1fs free before the %s' % (lim - t0, 'next B-roll / key line / end')
        if why:
            P.broll_log.append((c['t'], c['word'], 'skipped: ' + why))
            continue
        ends = [e for e in word_ends if t0 + BR_MIN <= e + 0.05 <= min(lim, t0 + BR_MAX)]
        t1 = min(ends + [min(lim, t0 + BR_MAX)], key=lambda e: abs(e + 0.05 - (t0 + BR_TARGET)))
        t1 = min(t1 + 0.05, lim, t0 + BR_MAX)
        pick = None                                   # unused first, then best-looking, then label preference
        pool = [s for s in shots if s['label'] in c['labels']]
        pool.sort(key=lambda s: (s['id'] in used, -s.get('score10', s['score']), c['labels'].index(s['label']),
                                 -(s['t1'] - s['t0'])))
        for s in pool:
            L = s['t1'] - s['t0']
            d = min(t1 - t0, L / BR_MIN_SPEED)
            if d >= BR_MIN - 1e-6:
                pick = (s, d)
                break
        if pick is None:
            P.broll_log.append((c['t'], c['word'], 'skipped: no usable %s shot' % '/'.join(c['labels'])))
            continue
        s, d = pick
        L = s['t1'] - s['t0']
        speed = min(1.0, L / d)
        src0 = s['t0'] + (L - d * speed) / 2.0
        b = dict(t0=t0, t1=t0 + d, t=c['t'], word=c['word'], k0=c['k0'], allowed=c['labels'], label=s['label'],
                 shot=s, speed=speed, src0=src0)
        chosen.append(b)
        used.add(s['id'])
        P.broll_log.append((c['t'], c['word'], 'B-roll shot #%02d %s %.1f-%.1fs' % (s['id'], s['label'], t0, t0 + d)))
    P.broll = sorted(chosen, key=lambda b: b['t0'])
    return P.broll


def broll_at(P, t):
    for b in getattr(P, 'broll', []):
        if b['t0'] <= t < b['t1']:
            return b
    return None


def broll_overlaps(P, t0, t1, pad=0.0):
    return any(t0 < b['t1'] + pad and t1 > b['t0'] - pad for b in getattr(P, 'broll', []))


def load_broll_frames(P):
    cap = cv2.VideoCapture(P.footage)
    P.foot_fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    for b in P.broll:
        f0 = int(math.floor(b['src0'] * P.foot_fps))
        f1 = int(math.ceil((b['src0'] + (b['t1'] - b['t0']) * b['speed']) * P.foot_fps)) + 1
        cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
        frs = []
        for _ in range(f1 - f0):
            ok, fr = cap.read()
            if not ok:
                break
            if P.opt.whole_room:                                          # v7: sharpen once, after the upscale
                frs.append(fr)
            else:
                blur = cv2.GaussianBlur(fr, (0, 0), 1.0)                 # light sharpen at source size
                frs.append(cv2.addWeighted(fr, 1.45, blur, -0.45, 0))
        b['frames'], b['f0'] = frs, f0
        b['xfer'] = None
        if P.opt.cinematic and getattr(P, 'talk_lab', None) is not None and frs:   # v7: match the talking shots
            st = lab_stats(frs[::max(1, len(frs) // 6)])
            b['xfer'] = match_params(st, P.talk_lab)
            b['lab_before'] = st[0]
            b['lab_after'] = lab_stats([apply_xfer(x, b['xfer']) for x in frs[::max(1, len(frs) // 6)]])[0]
        b['x_range'] = [1e9, -1e9]
    cap.release()


def footage_frame(P, b, t):
    """footage fills the 9:16 frame: centred crop, slow push-in, lanczos upscale + light sharpen, brand grade."""
    u = t - b['t0']
    d = b['t1'] - b['t0']
    fi = int(round((b['src0'] + u * b['speed']) * P.foot_fps)) - b['f0']
    src = b['frames'][int(clamp(fi, 0, len(b['frames']) - 1))]
    if b.get('xfer') is not None:
        src = apply_xfer(src, b['xfer'])
    sh, sw = src.shape[:2]
    if P.opt.whole_room:                                    # v7: show the WHOLE room - never the tight middle only
        p = clamp(u / max(0.1, d), 0, 1)
        p = 0.65 * p + 0.35 * ease_io(p)                    # slow, near-constant speed
        if b['shot'].get('kind') == 'detail':
            z = 1.0 + 0.08 * p                              # details: slow zoom-in
            ch = sh / z
            cw = ch * W / float(H)
            x0, y0 = (sw - cw) / 2.0, (sh - ch) / 2.0
        else:                                               # wide rooms: pan across the full width
            ch = float(sh)
            cw = min(sw, ch * W / float(H))
            if cw * H / float(W) < ch:
                ch = cw * H / float(W)
            q = p if b['shot'].get('pan_dir', 1) > 0 else 1 - p
            x0, y0 = (sw - cw) * q, (sh - ch) / 2.0
        b['x_range'] = [min(b['x_range'][0], x0), max(b['x_range'][1], x0 + cw)]
        b['src_w'] = sw
        s = W / cw
        M = np.array([[s, 0, -s * x0], [0, s, -s * y0]], np.float32)
        if P.sr is not None:
            src = P.sr.upsample(src)
            k_ = src.shape[1] / float(sw)
            M = np.array([[s / k_, 0, -s * x0], [0, s / k_, -s * y0]], np.float32)
        out = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        out = sharpen_nohalo(out)
        lut, vig = P.grade
        return grade(out, lut, vig)
    z = 1.0 + BR_PUSH * ease_io(u / max(0.1, d))
    ch = sh / z
    cw = ch * W / float(H)
    if cw > sw / z:
        cw = sw / z
        ch = cw * H / float(W)
    s = W / cw
    M = np.array([[s, 0, W / 2.0 - s * sw / 2.0], [0, s, H / 2.0 - s * sh / 2.0]], np.float32)
    out = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    blur = cv2.GaussianBlur(out, (0, 0), 2.4)
    out = cv2.addWeighted(out, 1.35, blur, -0.35, 0)
    lut, vig = P.grade
    return grade(out, lut, vig)


def sharpen_nohalo(img, amount=0.55, sigma=1.3):
    """mild unsharp mask clamped to the local 3x3 min/max - no bright/dark halos around edges."""
    blur = cv2.GaussianBlur(img, (0, 0), sigma)
    sh = cv2.addWeighted(img, 1 + amount, blur, -amount, 0)
    k = np.ones((3, 3), np.uint8)
    return np.minimum(np.maximum(sh, cv2.erode(img, k)), cv2.dilate(img, k))


def load_sr():
    """offline super-resolution: only if OpenCV dnn_superres AND a model file are already on disk (no download)."""
    try:
        from cv2 import dnn_superres
    except Exception:
        return None, 'no offline super-resolution available (cv2.dnn_superres missing) -> lanczos + halo-free sharpen'
    for name, algo, sc in (('FSRCNN_x4.pb', 'fsrcnn', 4), ('ESPCN_x4.pb', 'espcn', 4), ('EDSR_x4.pb', 'edsr', 4),
                           ('FSRCNN_x3.pb', 'fsrcnn', 3), ('ESPCN_x3.pb', 'espcn', 3)):
        p = find_model(name)
        if p:
            try:
                sr = dnn_superres.DnnSuperResImpl_create()
                sr.readModel(p)
                sr.setModel(algo, sc)
                return sr, 'offline super-resolution %s' % name
            except Exception:
                pass
    return None, 'no offline super-resolution model on disk -> lanczos + halo-free sharpen'


def lab_stats(frames):
    a = np.concatenate([cv2.cvtColor(f, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32) for f in frames])
    return a.mean(0), a.std(0)


def match_params(src, ref, strength=(0.55, 0.75, 0.75)):
    """moderated Reinhard transfer in Lab: means move part of the way, contrast within 0.8-1.25x."""
    (ms, ss), (mr, sr) = src, ref
    st = np.array(strength, np.float32)
    k = 1 + (np.clip(sr / np.maximum(ss, 1e-3), 0.8, 1.25) - 1) * st
    return k.astype(np.float32), ms.astype(np.float32), (ms + (mr - ms) * st).astype(np.float32)


def apply_xfer(img, xf):
    k, ms, tgt = xf
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    lab = (lab - ms) * k + tgt
    return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)


def talk_reference(upright, dur, n=6):
    frs = []
    for k in range(n):
        f = grab(upright, dur * (k + 0.5) / n, (270, 480))
        if f is not None:
            frs.append(f)
    return lab_stats(frs) if frs else None


def score_shots(footage, shots):
    """v7 shot score 0-10: sharpness (40 %), exposure - no blown windows (35 %), clean composition (25 %).
    Also measures the camera direction (pan_dir) for the whole-room pan."""
    cap = cv2.VideoCapture(footage)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    for s in shots:
        if not s['use'] or not s['label']:
            continue
        f0, f1 = int(round(s['t0'] * fps)), int(round(s['t1'] * fps))
        cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
        sh, bl, mn, ed, dxs, prev = [], [], [], [], [], None
        for i in range(f0, f1):
            ok, fr = cap.read()
            if not ok:
                break
            if (i - f0) % 2:
                continue
            g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
            if (i - f0) % 6 == 0:
                sh.append(cv2.Laplacian(g, cv2.CV_64F).var())
                bl.append(float((fr.max(2) >= 248).mean()))
                mn.append(float(g.mean()) / 255.0)
                ed.append(float((cv2.Canny(g, 80, 180) > 0).mean()))
            smf = cv2.resize(g, (160, 90), interpolation=cv2.INTER_AREA).astype(np.float64)
            if prev is not None:
                (dx, dy), _ = cv2.phaseCorrelate(prev, smf)
                dxs.append(dx)
            prev = smf
        if not sh:
            continue
        s_sharp = clamp((math.log10(float(np.median(sh)) + 1) - 1.6) / 1.4, 0, 1)
        blown, mean = float(np.mean(bl)), float(np.mean(mn))
        s_exp = 0.7 * clamp(1 - blown / 0.06, 0, 1) + 0.3 * clamp(1 - abs(mean - 0.5) / 0.35, 0, 1)
        s_clean = clamp(1 - (float(np.mean(ed)) - 0.04) / 0.14, 0, 1)
        s['q'] = dict(sharp=round(s_sharp, 2), exposure=round(s_exp, 2), clean=round(s_clean, 2),
                      blown_pct=round(100 * blown, 1), edges_pct=round(100 * float(np.mean(ed)), 1))
        s['score10'] = round(10 * (0.40 * s_sharp + 0.35 * s_exp + 0.25 * s_clean), 1)
        tot = float(np.sum(dxs)) if dxs else 0.0
        s['pan_dir'] = 1 if tot <= 0 else -1             # content drifts left = camera moves right -> pan L->R
        s['cam_dx'] = round(tot, 1)
        s.setdefault('kind', 'wide')
    cap.release()
    return shots


def plan_bubbles(P):
    """bubble: bottom-left, just above the lowest caption that runs during the B-roll."""
    for b in P.broll:
        caps = [c for c in P.caps if c['t0'] < b['t1'] and c['t1'] > b['t0']]
        top = min([c['box_rect'][1] for c in caps] + [CAP_MAX_Y])
        if P.opt.bubble_pop:                                 # v7: >= 60 px above the captions, even at 110 % pop
            cy = top - BUB_GAP_CAP - (BUB_RING + BUB_D / 2.0) * 1.10
        else:
            cy = top - 40 - BUB_RING - BUB_D / 2.0
        b['cap_top'] = top
        b['bub'] = (BUB_X0 + BUB_RING + BUB_D / 2.0, cy)
        fs = P.track.span(P.tl.o2s(b['t0']), P.tl.o2s(b['t1'] - 1e-3))
        if fs:
            f = np.median([[q['x'], q['y'], q['x'] + q['w'], q['y'] + q['h']] for q in fs], axis=0)
        else:
            f = np.array([W * 0.4, H * 0.25, W * 0.6, H * 0.35])
        fh = f[3] - f[1]
        side = clamp(2.5 * fh, 0.3 * W, W)
        cx, cy_ = (f[0] + f[2]) / 2.0, (f[1] + f[3]) / 2.0 + 0.22 * side
        b['bub_crop'] = (int(clamp(cx - side / 2, 0, W - side)), int(clamp(cy_ - side / 2, 0, H - side)), int(side))


def _disk(d, ss=4):
    m = Image.new('L', (d * ss, d * ss), 0)
    ImageDraw.Draw(m).ellipse([0, 0, d * ss - 1, d * ss - 1], fill=255)
    return np.asarray(m.resize((d, d), Image.LANCZOS), np.float32)[..., None] / 255.0


def bubble_assets(P):
    if getattr(P, 'bub_assets', None):
        return P.bub_assets
    D, R = BUB_D, BUB_RING
    yy = np.linspace(0, 1, D, dtype=np.float32)[:, None, None]
    top, bot = np.array(BLUE[::-1], np.float32), np.array(NAVY[::-1], np.float32)
    bg = np.broadcast_to(top * (1 - yy) + bot * yy, (D, D, 3)).copy()
    inner = _disk(D)
    ring = _disk(D + 2 * R)
    ring_spr = np.concatenate([np.full(ring.shape[:2] + (3,), 255, np.float32) * ring, ring], -1)
    pad = 40
    sh = Image.new('L', (D + 2 * R + 2 * pad, D + 2 * R + 2 * pad), 0)
    if P.opt.bubble_pop:                                     # v7: visible soft shadow
        ImageDraw.Draw(sh).ellipse([pad, pad + 14, pad + D + 2 * R, pad + 14 + D + 2 * R], fill=185)
        sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(13)), np.float32)[..., None] / 255.0
    else:
        ImageDraw.Draw(sh).ellipse([pad, pad + 10, pad + D + 2 * R, pad + 10 + D + 2 * R], fill=125)
        sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(16)), np.float32)[..., None] / 255.0
    sh_spr = np.concatenate([np.zeros(sh.shape[:2] + (3,), np.float32), sh], -1)
    P.bub_assets = dict(bg=bg, inner=inner, ring=ring_spr, shadow=sh_spr, pad=pad)
    return P.bub_assets


def draw_bubble(P, fr, t, b, upright_frame, mask_full_):
    """Umesh as a round cut-out: person (segmentation) on a Blue->Navy disc, white 6 px ring, soft shadow."""
    A = bubble_assets(P)
    D, R = BUB_D, BUB_RING
    x0, y0, side = b['bub_crop']
    lut, vig = P.grade
    crop = upright_frame[y0:y0 + side, x0:x0 + side]
    crop = cv2.resize(grade(np.ascontiguousarray(crop), lut, np.ones((side, side, 1), np.float32) * 1.0),
                      (D, D), interpolation=cv2.INTER_AREA).astype(np.float32)
    mk = cv2.resize(mask_full_[y0:y0 + side, x0:x0 + side], (D, D), interpolation=cv2.INTER_LINEAR)[..., None]
    img = crop * mk + A['bg'] * (1 - mk)
    spr = np.concatenate([img * A['inner'], A['inner']], -1)
    fpsf = float(P.fps)
    f_in, f_out = (t - b['t0']) * fpsf, (b['t1'] - t) * fpsf
    if f_in < BUB_IN_F * 0.6:
        s = 0.55 + 0.53 * ease_out(f_in / (BUB_IN_F * 0.6))              # pop 55 -> 108 -> 100 %
    elif f_in < BUB_IN_F:
        s = 1.08 - 0.08 * ease_io((f_in - BUB_IN_F * 0.6) / (BUB_IN_F * 0.4))
    else:
        s = 1.0
    a = clamp(f_in / 2.0, 0, 1) * clamp(f_out / BUB_OUT_F, 0, 1)
    s *= 0.85 + 0.15 * clamp(f_out / BUB_OUT_F, 0, 1)
    if P.opt.bubble_pop:                                     # v7: pop 0 -> 110 -> 100 % over 8 frames, no fade
        fi_ = math.floor(f_in + 1e-6) + 0.4                       # whole frames since the B-roll started
        if fi_ < 5:
            s = 1.10 * ease_out(fi_ / 5.0)
        elif fi_ < BUB_POP_F:
            s = 1.10 - 0.10 * ease_io((fi_ - 5) / float(BUB_POP_F - 5))
        else:
            s = 1.0
        s *= clamp(f_out / 3.0, 0, 1) ** 0.6                 # pops out again on the last 3 frames
        a = 1.0 if s > 0.03 else 0.0
        P.bub_scales = getattr(P, 'bub_scales', []) + [(round(f_in, 1), round(s, 3))]
    cx, cy = b['bub']
    bl = P.blitter
    bl.blit_scaled(fr, A['shadow'], cx, cy, s, a, 'bubble')
    r1 = bl.blit_scaled(fr, A['ring'], cx, cy, s, a, 'bubble')
    bl.blit_scaled(fr, spr, cx, cy, s, a, 'bubble')
    return r1


# ================================================================== v8 GRAPHICS PLAN  (--graphics plan.json)
# Topic header (line-icon between orange hairlines, letter-spaced kicker, Montserrat Bold headline), numbered tips,
# photo cards (rounded, orange hairline border, soft shadow, slight 3D tilt, Ken Burns, rise in from his chest),
# floor-plan reveal (navy + glow, room outline + soft fill). Umesh is moved down / shrunk so nothing covers his face;
# the gap is filled with a blurred, darkened copy of the frame. Without --graphics nothing here runs (= v7).
HDR_SIDE, HDR_KICK_C, HDR_HEAD_C = 40, 34, 52   # v8e compact pill
HDR_SELLER_EM, HDR_SELLER_MIN = 104, 80          # v8f Seller-Tips header
HDR_TOP = TOP_SAFE + 10                # header top; nothing above TOP_SAFE except the progress bar
HDR_ICON = 40                         # line-icon / number circle size (px)
HDR_LINE = 96                         # length of each orange hairline (px)
HDR_KICK_EM, HDR_KICK_MIN, HDR_HEAD_EM, HDR_HEAD_MIN = 44, 40, 80, 72   # v8c: kicker >= 40 px bold, headline >= 72 px
HDR_TRACK = 0.22                      # kicker letter spacing (em)
HDR_IN_F, HDR_OUT_F, HDR_RISE, HDR_LAG, HDR_DELAY = 8, 3, 0, 1, 0   # rise in 9 f (+1 f stagger per line)
HDR_FACE_GAP, HDR_SCALE_MIN = 14, 0.0   # header stays this far above the top of his face; smallest header scale
SPLIT_Y = 886                         # 46 %        # photo card: navy panel (header + card) above, his normal video below
CARD_TOP = 388                        # v8c: under the header, inside the navy panel
HAIR_K, CHIN_K, HEADROOM = 0.27, 0.06, 0.03 * H   # hair ~0.27 face-heights above the face box, chin ~0.06 above
                                      # its bottom (measured on this footage); >= 3 % room above his hair
CARD_W, CARD_H = 960, 360             # split card (20 % - 39 %); captions sit in the navy strip under it
CARD_FW, CARD_FH = 1000, 960          # full card (his face not in the shot)
CARD_R, CARD_BORDER, CARD_KB, CARD_MIN, CARD_SLIDE_F = 28, 3, 0.07, 0.9, 5
CARD_IN_F, CARD_OUT_F, CARD_AWAY_F, EDGE5 = 12, 8, 6, 0.05   # v8e cards: 12 f in, 8 f out
CARD_CAP_EM, CARD_CAP_GAP = 64, 28
CARD_MIN_ON = 2.0                     # v8h: every photo card is on screen at least 2.0 s
CARD_HOLD = 2.8                       # v8g: default time a photo card stays up (until the next topic at the latest)
IG_BOTTOM, IG_RIGHT, IG_TOP = 0.85, 0.88, 0.08     # v8f Instagram safe zones
CARD_TILT = (3.0, -5.0)
CARD_ENTRIES = ('flip', 'slide', 'pop')            # v9: photo card entries, in turn
PLAN_W, PLAN_TOP, PLAN_HL_DELAY, PLAN_HL_F = 900, 250, 0.35, 10
GFX_TYPES = ('header', 'tip', 'photo', 'plan')
LINE_ICONS = ('house', 'tag', 'people', 'pool', 'sun', 'map-pin', 'key', 'star', 'checklist', 'calendar', 'phone',
              'bed', 'bath', 'car', 'kitchen', 'expand',
              'check', 'cross', 'heart', 'envelope', 'dollar', 'chart-up', 'chart-down', 'scale', 'magnifier', 'buyer',
              'eye', 'sparkle', 'warning', 'link', 'arrow-down')                         # v9 explainer icons   # the 15 asked for + "expand" (block / land size)
GFX_GLUE = {'&', '+', '·', '-', '/', '|', 'and', 'a', 'the', 'of'}



# ---- line icons (drawn in code, 100x100 grid, no downloads)
def line_icon(key, px, rgb=WHITE, sw=6.5):
    """thin line-icon -> PIL RGBA (px x px), 4x supersampled, round caps."""
    ss = 4
    S = px * ss / 100.0
    m = Image.new('L', (px * ss, px * ss), 0)
    d = ImageDraw.Draw(m)
    w = max(2, int(round(sw * S)))

    def L(*pts, closed=False):
        pts = list(pts) + ([pts[0]] if closed else [])
        d.line([(x * S, y * S) for x, y in pts], fill=255, width=w, joint='curve')
        for x, y in pts:
            d.ellipse([x * S - w / 2.0, y * S - w / 2.0, x * S + w / 2.0, y * S + w / 2.0], fill=255)

    def C(cx, cy, r, a0=0, a1=360):
        d.arc([(cx - r) * S - w / 2.0, (cy - r) * S - w / 2.0, (cx + r) * S + w / 2.0, (cy + r) * S + w / 2.0],
              a0, a1, fill=255, width=w)

    def DOT(cx, cy, r):
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255)

    def wave(y, x0=10, x1=90, amp=4.0, per=20.0):
        L(*[(x, y + amp * math.sin((x - x0) / per * 2 * math.pi)) for x in np.linspace(x0, x1, 33)])

    k = key
    if k == 'house':
        L((10, 48), (50, 14), (90, 48)); L((22, 40), (22, 86), (78, 86), (78, 40)); L((42, 86), (42, 62), (58, 62), (58, 86))
    elif k == 'tag':
        L((14, 50), (50, 14), (86, 14), (86, 50), (50, 86), closed=True); C(68, 32, 6)
    elif k == 'people':
        C(36, 32, 12); C(36, 82, 24, 180, 360); C(70, 36, 9); L((62, 62), (70, 60)); C(70, 80, 18, 250, 360)
    elif k == 'pool':
        L((34, 60), (34, 22)); C(42, 22, 8, 180, 360); L((58, 60), (58, 22)); C(66, 22, 8, 180, 360)
        L((34, 34), (58, 34)); L((34, 48), (58, 48)); wave(72); wave(86)
    elif k == 'sun':
        C(50, 50, 15)
        for a in range(0, 360, 45):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            L((50 + 26 * ca, 50 + 26 * sa), (50 + 37 * ca, 50 + 37 * sa))
    elif k == 'map-pin':
        C(50, 38, 25, 150, 360); C(50, 38, 25, 0, 30)
        L((50 + 25 * math.cos(math.radians(150)), 38 + 25 * math.sin(math.radians(150))), (50, 90),
          (50 + 25 * math.cos(math.radians(30)), 38 + 25 * math.sin(math.radians(30))))
        C(50, 38, 9)
    elif k == 'key':
        C(28, 50, 16); L((44, 50), (90, 50)); L((76, 50), (76, 64)); L((88, 50), (88, 60))
    elif k == 'star':
        pts = []
        for i in range(10):
            r = 40 if i % 2 == 0 else 17
            a = math.radians(-90 + 36 * i)
            pts.append((50 + r * math.cos(a), 54 + r * math.sin(a)))
        L(*pts, closed=True)
    elif k == 'checklist':
        for y in (24, 50, 76):
            L((12, y), (18, y + 6), (29, y - 6)); L((42, y), (88, y))
    elif k == 'calendar':
        L((14, 24), (86, 24), (86, 86), (14, 86), closed=True); L((14, 42), (86, 42))
        L((32, 14), (32, 30)); L((68, 14), (68, 30))
        for x, y in ((32, 58), (50, 58), (68, 58), (32, 72), (50, 72)):
            DOT(x, y, 4)
    elif k == 'phone':
        L((30, 10), (70, 10), (70, 90), (30, 90), closed=True); L((44, 20), (56, 20)); DOT(50, 80, 4)
    elif k == 'bed':
        L((12, 26), (12, 84)); L((12, 54), (88, 54), (88, 84)); L((12, 68), (88, 68)); L((20, 54), (20, 42), (40, 42), (40, 54))
    elif k == 'bath':
        L((8, 50), (92, 50)); L((16, 50), (16, 64), (28, 78), (72, 78), (84, 64), (84, 50))
        L((30, 78), (26, 88)); L((70, 78), (74, 88)); L((24, 50), (24, 20), (38, 20), (38, 28))
    elif k == 'car':
        L((22, 70), (10, 70), (10, 54), (22, 50), (32, 32), (68, 32), (80, 50), (90, 54), (90, 70), (78, 70))
        L((40, 70), (60, 70)); C(31, 70, 9); C(69, 70, 9); L((26, 50), (74, 50))
    elif k == 'kitchen':
        L((18, 44), (82, 44)); L((24, 44), (24, 76), (30, 84), (70, 84), (76, 76), (76, 44))
        L((12, 52), (24, 52)); L((76, 52), (88, 52)); L((44, 36), (56, 36))
        for x in (38, 50, 62):
            L((x, 26), (x + 4, 20), (x, 14))
    elif k == 'expand':
        L((14, 34), (14, 14), (34, 14)); L((66, 14), (86, 14), (86, 34)); L((86, 66), (86, 86), (66, 86))
        L((34, 86), (14, 86), (14, 66)); L((14, 14), (36, 36)); L((86, 14), (64, 36)); L((86, 86), (64, 64))
        L((14, 86), (36, 64))
    elif k == 'check':
        L((16, 52), (40, 76), (86, 26))
    elif k == 'cross':
        L((22, 22), (78, 78)); L((78, 22), (22, 78))
    elif k == 'heart':
        C(32, 36, 18, 135, 360); C(68, 36, 18, 180, 405)
        L((19.3, 48.7), (50, 84), (80.7, 48.7))
    elif k == 'envelope':
        L((10, 24), (90, 24), (90, 78), (10, 78), closed=True); L((10, 26), (50, 56), (90, 26))
        L((10, 76), (38, 48)); L((90, 76), (62, 48))
    elif k == 'dollar':
        C(50, 50, 40)
        L((62, 34), (56, 29), (44, 29), (37, 35), (38, 44), (46, 49), (55, 51), (63, 56), (63, 65), (56, 71),
          (44, 71), (37, 65))
        L((50, 20), (50, 29)); L((50, 71), (50, 80))
    elif k == 'chart-up':
        L((12, 12), (12, 88), (88, 88)); L((22, 72), (42, 52), (56, 62), (82, 32)); L((66, 30), (84, 30), (84, 48))
    elif k == 'chart-down':
        L((12, 12), (12, 88), (88, 88)); L((22, 28), (42, 50), (56, 40), (82, 70)); L((66, 72), (84, 72), (84, 54))
    elif k == 'scale':
        L((50, 14), (50, 84)); L((30, 86), (70, 86)); L((16, 26), (84, 26)); DOT(50, 14, 5)
        L((16, 26), (6, 52)); L((16, 26), (26, 52)); C(16, 52, 10, 0, 180)
        L((84, 26), (74, 52)); L((84, 26), (94, 52)); C(84, 52, 10, 0, 180)
    elif k == 'magnifier':
        C(42, 42, 26); L((61, 61), (88, 88))
    elif k == 'buyer':
        C(50, 30, 16); C(50, 92, 34, 200, 340); L((50, 52), (44, 64), (50, 74), (56, 64), closed=True)
    elif k == 'eye':
        C(50, 92, 56, 225, 315); C(50, 8, 56, 45, 135); C(50, 50, 13); DOT(50, 50, 5)
    elif k == 'sparkle':
        L((44, 12), (50, 40), (78, 46), (50, 52), (44, 82), (38, 52), (10, 46), (38, 40), closed=True)
        L((76, 12), (76, 28)); L((68, 20), (84, 20)); L((80, 70), (80, 86)); L((72, 78), (88, 78))
    elif k == 'warning':
        L((50, 10), (92, 86), (8, 86), closed=True); L((50, 38), (50, 62)); DOT(50, 74, 5)
    elif k == 'link':
        for cx_, cy_ in ((37, 63), (63, 37)):
            ux, uy = math.cos(math.radians(-45)), math.sin(math.radians(-45))
            px_, py_ = -uy, ux
            hl, r_ = 14, 13
            pts = []
            for a in np.linspace(-90, 90, 13):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                pts.append((cx_ + ux * (hl + r_ * ca) + px_ * r_ * sa, cy_ + uy * (hl + r_ * ca) + py_ * r_ * sa))
            for a in np.linspace(90, 270, 13):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                pts.append((cx_ + ux * (-hl + r_ * ca) + px_ * r_ * sa, cy_ + uy * (-hl + r_ * ca) + py_ * r_ * sa))
            L(*pts, closed=True)
    elif k == 'arrow-down':
        L((50, 10), (50, 84)); L((22, 58), (50, 86), (78, 58))
    else:
        raise ValueError('unknown line icon "%s" (have: %s)' % (key, ', '.join(LINE_ICONS)))
    m = m.resize((px, px), Image.LANCZOS)
    out = Image.new('RGBA', (px, px), tuple(rgb) + (255,))
    out.putalpha(m)
    return out


def spaced_sprite(text, key, em, rgb, track=0.0, shadow=(0, 3, 6, 0.55, BLACK)):
    """one line of letter-spaced text -> (pm sprite, info) like text_sprite (cap top at info['cap_y0'])."""
    f = font(key, em)
    ch = cap_h(key, em)
    adv = [f.getlength(c) for c in text]
    tr = track * em
    width = sum(adv) + tr * max(0, len(text) - 1)
    pad = int(em * 0.4 + (shadow[2] * 2 if shadow else 0))
    Wd, Hd = int(width + 2 * pad) + 2, int(ch + 0.3 * em + 2 * pad) + 2
    txt = Image.new('L', (Wd, Hd), 0)
    d = ImageDraw.Draw(txt)
    x = pad
    for c, a in zip(text, adv):
        d.text((x, pad + ch), c, font=f, fill=255, anchor='ls')
        x += a + tr
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    if shadow:
        dx, dy, blur, op, scol = shadow
        sh = txt.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
        s2 = Image.new('L', (Wd, Hd), 0)
        s2.paste(sh, (dx, dy))
        tmp = Image.new('RGBA', (Wd, Hd), tuple(scol) + (255,))
        tmp.putalpha(s2)
        img = Image.alpha_composite(img, tmp)
    col = Image.new('RGBA', (Wd, Hd), tuple(rgb) + (255,))
    col.putalpha(txt)
    img = Image.alpha_composite(img, col)
    return pil_to_pm(img), dict(w=Wd, h=Hd, cap_x0=pad, cap_y0=pad, text_w=width, cap_h=ch)


def _soft_shadow(alpha_img, blur, op, dy=0):
    """PIL L mask -> RGBA black shadow."""
    sh = alpha_img.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
    s2 = Image.new('L', alpha_img.size, 0)
    s2.paste(sh, (0, dy))
    out = Image.new('RGBA', alpha_img.size, BLACK + (255,))
    out.putalpha(s2)
    return out


# ---- v8g: which take / sentences to use, and the work cache
def _find_src(words, v, start=0, end=False):
    """phrase he says ("this one is#2" = 2nd time) or seconds of the input clip -> index of its first word
    (or of its last word with end=True) in the source transcript, searching from word index 'start'."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        if end:
            c = [i for i, w in enumerate(words) if w['s'] < float(v) and i >= start]
            return c[-1] if c else None
        c = [i for i, w in enumerate(words) if w['e'] > float(v) and i >= start]
        return c[0] if c else None
    ph, occ = str(v).strip(), 1
    m = re.match(r'^(.*)#(\d+)$', ph)
    if m:
        ph, occ = m.group(1), int(m.group(2))
    target = _wcore(ph)
    if not target:
        return None
    starts, s_ = [], ''
    for w in words:
        starts.append(len(s_))
        s_ += _wcore(w['w'])
    pos = starts[start] if start < len(starts) else len(s_)
    found = 0
    while True:
        k = s_.find(target, pos)
        if k < 0:
            return None
        if k in starts:
            found += 1
            if found == occ:
                i = starts.index(k)
                j = max(q for q in range(len(starts)) if starts[q] < k + len(target))
                return j if end else i
        pos = k + 1


def plan_select(words, G):
    """v8g plan keys: "use": {"from": .., "to": ..} keeps only that take (he often says the speech more than once);
    "drop": [{"from": .., "to": ..}] leaves out sentences (an address, an unclear line). from / to = a phrase he says
    (as printed in the transcript, "#2" = 2nd time) or seconds of the input clip. Returns {word index: reason}."""
    out, log_ = {}, []
    lo, hi = 0, len(words) - 1
    u = G.get('use')
    if u:
        a = _find_src(words, u.get('from')) if u.get('from') is not None else 0
        b = _find_src(words, u.get('to'), start=a or 0, end=True) if u.get('to') is not None else len(words) - 1
        if a is None or b is None or b < a:
            raise SystemExit('plan "use": "%s" .. "%s" not found in the transcript - copy the words from the printed '
                             'transcript (or give seconds)' % (u.get('from'), u.get('to')))
        lo, hi = a, b
        for i in range(len(words)):
            if i < a or i > b:
                out[i] = 'other take (plan "use")'
        log_.append('use %.2f-%.2fs: "%s ... %s" (%d words)' % (words[a]['s'], words[b]['e'], words[a]['w'],
                                                                words[b]['w'], b - a + 1))
    for d in G.get('drop', []) or []:
        a = _find_src(words, d.get('from'), start=lo)
        b = _find_src(words, d.get('to', d.get('from')), start=a if a is not None else lo, end=True)
        if a is None or b is None or b < a or a > hi:
            log_.append('drop "%s" .. "%s": not found - nothing dropped' % (d.get('from'), d.get('to')))
            continue
        b = min(b, hi)
        for i in range(a, b + 1):
            out[i] = 'left out (plan "drop")'
        log_.append('drop %.2f-%.2fs: "%s"' % (words[a]['s'], words[b]['e'], ' '.join(w['w'] for w in words[a:b + 1])))
    return out, log_


def _stamp(*parts):
    return '|'.join(str(p) for p in parts)


def src_stamp(src):
    st = os.stat(src)
    return _stamp(os.path.abspath(src), st.st_size, int(st.st_mtime))


def cache_ok(work, name, stamp, files):
    p = os.path.join(work, name + '.stamp')
    return os.path.exists(p) and open(p).read() == stamp and all(os.path.exists(f) for f in files)


def cache_put(work, name, stamp):
    open(os.path.join(work, name + '.stamp'), 'w').write(stamp)


# ---- the plan file
def load_graphics(path):
    """plan.json: a list of items, or {"items": [...], "hook": ..., "fixes": [...], "facts": [...]}.
    item = {start, end, type: header|tip|photo|plan, kicker, headline, icon, image, highlight, focus, hide}
    start / end: seconds in the INPUT clip, or a phrase he says ("three bedroom", "front area#2")."""
    data = json.load(open(path))
    if isinstance(data, list):
        data = dict(items=data)
    base = os.path.dirname(os.path.abspath(path))
    items = []
    for i, it in enumerate(data.get('items', [])):
        it = dict(it)
        it['type'] = it.get('type', 'header').lower()
        if it['type'] not in GFX_TYPES + EXP_TYPES:
            raise SystemExit('graphics item %d: unknown type "%s"' % (i + 1, it['type']))
        if it['type'] in EXP_TYPES:                                     # v9 explainer item
            if not it.get('parts'):
                raise SystemExit('graphics item %d (%s) needs "parts"' % (i + 1, it['type']))
            for p in it['parts']:
                if p.get('icon') and p['icon'] not in LINE_ICONS:
                    raise SystemExit('graphics item %d: unknown icon "%s" (have: %s)' % (i + 1, p['icon'],
                                                                                       ', '.join(LINE_ICONS)))
                if p.get('image') and not os.path.isabs(p['image']):
                    p['image'] = os.path.join(base, p['image'])
        if it.get('icon') and it['icon'] not in LINE_ICONS:
            raise SystemExit('graphics item %d: unknown icon "%s" (have: %s)' % (i + 1, it['icon'], ', '.join(LINE_ICONS)))
        if it['type'] in ('photo', 'plan'):
            f = it.get('image')
            if not f:
                raise SystemExit('graphics item %d (%s) needs "image"' % (i + 1, it['type']))
            it['image'] = f if os.path.isabs(f) else os.path.join(base, f)
            if not os.path.exists(it['image']):
                raise SystemExit('graphics item %d: image not found: %s' % (i + 1, it['image']))
        if 'start' not in it:
            raise SystemExit('graphics item %d needs "start"' % (i + 1))
        it['idx'] = i
        items.append(it)
    data['items'] = items
    data['path'] = os.path.abspath(path)
    return data


def apply_word_fixes(words, fixes):
    """plan "fixes": [{"from": "shade", "to": "shed"}, ...] - whole words, only what the audio supports."""
    done = []
    for fx in fixes or []:
        a, b = fx['from'].lower(), fx['to']
        n = 0
        if len(a.split()) > 1:                       # v8h: phrase fix ("this decision" -> "this dry season")
            fa, tb = [core(x) for x in a.split()], b.split()
            L = len(fa)
            for k in range(len(words) - L + 1):
                if [core(words[k + j]['w']) for j in range(L)] == fa:
                    for j in range(L):
                        new = tb[j] if j < L - 1 else ' '.join(tb[L - 1:])
                        words[k + j]['w'] = _repl(words[k + j]['w'], new)
                    n += 1
            done.append('%s -> %s (%dx)' % (fx['from'], b, n))
            continue
        for w in words:
            if core(w['w']) == core(a):
                w['w'] = _repl(w['w'], b)
                n += 1
        done.append('%s -> %s (%dx)' % (fx['from'], b, n))
    return done


def _wcore(t):
    return re.sub(r'[^a-z0-9²]', '', t.lower())


def gfx_find(P, phrase, end=False):
    """phrase he says -> output time of its first word (or end of its last word). "phrase#2" = 2nd time."""
    occ = 1
    m = re.match(r'^(.*)#(\d+)$', phrase.strip())
    if m:
        phrase, occ = m.group(1), int(m.group(2))
    target = _wcore(phrase)
    if not target:
        return None
    cores = [_wcore(w['w']) for w in P.words]
    starts, s = [], ''
    for c in cores:
        starts.append(len(s))
        s += c
    found, pos = 0, 0
    while True:
        k = s.find(target, pos)
        if k < 0:
            return None
        if k in starts:
            found += 1
            if found == occ:
                i = starts.index(k)
                j = max(q for q in range(len(starts)) if starts[q] < k + len(target))
                return P.words[j]['eo'] if end else P.words[i]['so']
        pos = k + 1


def gfx_find_idx(P, phrase):
    """phrase -> (first word index, last word index) in P.words, or None."""
    target = _wcore(phrase)
    cores = [_wcore(w['w']) for w in P.words]
    starts, s_ = [], ''
    for c_ in cores:
        starts.append(len(s_))
        s_ += c_
    k = s_.find(target)
    while k >= 0 and k not in starts:
        k = s_.find(target, k + 1)
    if k < 0:
        return None
    i = starts.index(k)
    j = max(q for q in range(len(starts)) if starts[q] < k + len(target))
    return i, j


def gfx_time(P, v, end=False):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return P.tl.s2o(float(v))
    return gfx_find(P, str(v), end)


def schedule_graphics(P, G):
    """resolve the plan into output times: headers (with tips), cards (photo) and the plan reveal."""
    fpsf = float(P.fps)
    log_ = []
    heads, cards = [], []
    tips = [it for it in G['items'] if it['type'] == 'tip']
    for it in G['items']:
        t0 = gfx_time(P, it['start'])
        t1 = gfx_time(P, it.get('end'), end=True)
        if t0 is None:
            log_.append('item %d "%s": start "%s" not found in the transcript - skipped'
                        % (it['idx'] + 1, it.get('headline', it['type']), it['start']))
            continue
        if it.get('end') is not None and t1 is None:
            log_.append('item %d: end "%s" not found - using the next item' % (it['idx'] + 1, it['end']))
        it['t_word'] = t0
        if it['type'] == 'tip' and getattr(P, 'exp_on', False):
            continue                                       # v9b: a tip is a hero tip explainer (badge + his words)
        if it['type'] in ('header', 'tip') or (it['type'] in ('photo', 'plan') and it.get('headline')
                                                 and not any(h.get('start') is not None for h in G['items']
                                                             if h['type'] in ('header', 'tip'))):
            h = dict(item=it, kicker=it.get('kicker', ''), headline=it.get('headline', ''), icon=it.get('icon'),
                     short=it.get('short'),
                     t0=max(0.0, t0 - 0.10), t_end=t1, tip=None)
            if it['type'] == 'tip':
                n = it.get('n') or (tips.index(it) + 1)
                N = it.get('of') or len(tips)
                h['tip'], h['kicker'] = (n, N), 'TIP %d OF %d' % (n, N)
            heads.append(h)
        if it['type'] in ('photo', 'plan'):
            cards.append(dict(item=it, kind=it['type'], t0=max(0.0, t0 - 0.05), t_end=t1, image=it['image']))
    heads.sort(key=lambda h: h['t0'])
    end_max = P.speech_end                                # v8e: the last header stays until the end card
    for k, h in enumerate(heads):
        nxt = heads[k + 1]['t0'] if k + 1 < len(heads) else end_max
        h['t1'] = min(nxt, h['t_end'] + 0.4) if h['t_end'] is not None else nxt
        h['t1'] = min(h['t1'], end_max)
        h['instant'] = False
    if getattr(P, 'hook_on', False):                     # v8g: a text hook (behind his head) owns the top first
        for h in heads:
            h['t0'] = max(h['t0'], P.hook_t1 + HOOK_EASE / fpsf)
    elif heads and heads[0]['t0'] <= 0.35:
        heads[0]['t0'], heads[0]['instant'] = 0.0, True
    heads = [h for h in heads if h['t1'] - h['t0'] > 0.3]
    cards.sort(key=lambda c: c['t0'])
    if getattr(P, 'title_text', None):                  # v8i: the cover title owns the first ~2 s
        for c in cards:
            c['t0'] = max(c['t0'], TITLE_T1 + 0.05)
        for h in heads:
            h['t0'] = max(h['t0'], TITLE_T1 + 0.05)
    for k, c in enumerate(cards):
        nd = 2 * CARD_SLIDE_F / fpsf + (CARD_MIN if c['kind'] == 'photo' else 2.0)
        t1 = (c['t_end'] + (0.25 if c['kind'] == 'photo' else 0.4)) if c['t_end'] is not None else \
            c['t0'] + max(nd, CARD_HOLD if c['kind'] == 'photo' else 0)     # v8g: a card holds ~2.8 s by default
        c['t1'] = max(t1, c['t0'] + nd)
        if k + 1 < len(cards):
            c['t1'] = min(c['t1'], cards[k + 1]['t0'] - 0.08)
        nh = [h['t0'] for h in heads if h['t0'] > c['t0'] + 0.3]
        if nh:                                                    # a card never runs into the next topic
            c['t1'] = min(c['t1'], nh[0] + (0.10 if c['kind'] == 'photo' else 0.0))
        if c['kind'] == 'photo':                                  # v8h: a photo card is up >= 2.0 s, even if
            lim = cards[k + 1]['t0'] + CARD_OUT_F / fpsf if k + 1 < len(cards) else 1e9   # the next topic starts
            c['t1'] = max(c['t1'], min(c['t0'] + CARD_MIN_ON + 0.15, lim))
        c['t1'] = min(c['t1'], P.speech_end - 0.05)
    cards = [c for c in cards if c['t1'] - c['t0'] >= 2 * CARD_SLIDE_F / fpsf + 0.4]
    for k in range(len(cards) - 1):                            # v8e carousel: two things in one topic
        a_, b_ = cards[k], cards[k + 1]
        if a_['kind'] == b_['kind'] == 'photo' and b_['t0'] - a_['t1'] < 2.5 and \
                not any(a_['t1'] - 0.05 < h['t0'] <= b_['t0'] + 0.05 for h in heads):
            a_['t1'] = b_['t0'] + CARD_OUT_F / fpsf
            a_['carousel'] = True
    P.gfx_heads, P.gfx_cards = heads, cards
    P.gfx_log = log_
    return heads, cards


# ---- header sprites (scale k < 1 = smaller header when his face sits high)
def _stack_lines(sprs, align, gap):
    """stack text sprites (pm, info) into one sprite; info like text_sprite (cap top of the first line)."""
    if len(sprs) == 1:
        return sprs[0]
    tws = [inf['text_w'] for _, inf in sprs]
    tw_ = max(tws)
    pad = max(inf['cap_x0'] for _, inf in sprs)
    pady = sprs[0][1]['cap_y0']
    lh = sprs[0][1]['cap_h'] + gap
    Wc = int(tw_ + 2 * pad) + 4
    Hc = int(pady * 2 + lh * (len(sprs) - 1) + sprs[0][1]['cap_h']) + 8
    can = np.zeros((Hc, Wc, 4), np.float32)
    for i, (spr, inf) in enumerate(sprs):
        if align == 'left':
            tx = pad
        elif align == 'right':
            tx = pad + tw_ - inf['text_w']
        else:
            tx = pad + (tw_ - inf['text_w']) / 2.0
        x = int(round(tx - inf['cap_x0']))
        y = int(round(pady + i * lh - inf['cap_y0']))
        h_, w_ = spr.shape[:2]
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(Wc, x + w_), min(Hc, y + h_)
        if x1 <= x0 or y1 <= y0:
            continue
        s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
        reg = can[y0:y1, x0:x1]
        reg[:] = s + reg * (1 - s[..., 3:4])
    return can, dict(w=Wc, h=Hc, cap_x0=pad, cap_y0=pady, text_w=tw_, cap_h=lh * (len(sprs) - 1) + sprs[0][1]['cap_h'])


def _wrap(text, key, em, maxw):
    if ' · ' in text:                                # keep "3 BED" / "2 BATH" together: break after a dot
        units = text.split(' · ')
        lines, cur = [], ''
        for u_ in units:
            t_ = (cur + ' · ' + u_) if cur else u_
            if cur and tw(key, t_, em) > maxw:
                lines.append(cur + ' ·')
                cur = u_
            else:
                cur = t_
        if cur:
            lines.append(cur)
        return lines
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t_ = (cur + ' ' + w_).strip()
        if cur and tw(key, t_, em) > maxw:
            lines.append(cur)
            cur = w_
        else:
            cur = t_
    if cur:
        lines.append(cur)
    return lines


HDR_EM_MAX, HDR_EM_MIN = 110, 52          # v8h: one-line header size range (px em) - shrink, never shorten
HDR_MAXW = 0.92 * W                        # widest header line (icon / tip badge included)
HDR_Y0 = IG_TOP * H + 14                   # top of the letters' white outline: below Instagram's top 8 % (pop incl.)
HDR_HIDE_MAX, HDR_LETTER_VIS = 0.10, 0.60  # behind his head: <= 10 % of the letters hidden; a letter is readable
                                           # when >= 60 % of it is visible; every word must stay readable
HDR_ABOVE_GAP = 10                         # px between the header and his hair when it sits above his head
HDR_SIDE_X = 0.05 * W                      # corner placement: the line starts / ends 5 % in from the edge
HDR_MODE_COST = {'above': 0, 'behind': 6, 'corner': 14, 'chest': 24}   # px of size a placement is "worth"
HDR_PAD = 20


def hdr_geom(h, em, icon=True, align='center', y0=HDR_Y0):
    """geometry of a ONE-line header at size em: sprite size, its top-left on screen and every letter's box."""
    head = (h['headline'] or '').upper()
    f = font('blk', em)
    ch = cap_h('blk', em)
    sw = max(6, int(round(0.10 * em)))
    has_ic = bool(icon and (h.get('icon') or h.get('tip')))
    icon_px = int(round(em * 0.95)) if has_ic else 0
    gap = int(0.22 * em) if has_ic else 0
    adv, x = [], 0.0
    for c_ in head:
        adv.append(x)
        x += f.getlength(c_)
    tw_ = x
    content_w = icon_px + gap + tw_ + 2 * sw
    bw = int(content_w + 2 * HDR_PAD) + 2
    bh = int(ch + 2 * sw + 2 * HDR_PAD + 0.2 * em)
    if align == 'left':
        cx0 = HDR_SIDE_X
    elif align == 'right':
        cx0 = W - HDR_SIDE_X - content_w
    else:
        cx0 = W / 2.0 - content_w / 2.0
    sx, sy = cx0 - HDR_PAD, y0 - HDR_PAD
    ox, oy = HDR_PAD + sw + icon_px + gap, HDR_PAD + sw
    letters, wi = [], 0
    for i, c_ in enumerate(head):
        if c_ == ' ':
            wi += 1
            continue
        letters.append((sx + ox + adv[i], sx + ox + adv[i] + f.getlength(c_), wi, c_))
    return dict(em=em, ch=ch, sw=sw, icon_px=icon_px, gap=gap, tw=tw_, bw=bw, bh=bh, sx=sx, sy=sy, ox=ox, oy=oy,
                adv=adv, head=head, letters=letters, cap_top=sy + oy, base=sy + oy + ch, x0=cx0,
                x1=cx0 + content_w, y_top=y0, y_bot=sy + oy + ch + sw, has_ic=has_ic, align=align, icon=icon)


def hdr_em_fit(h, icon=True, maxw=HDR_MAXW):
    """biggest em (<= 110) whose one-line header fits maxw."""
    g = hdr_geom(h, 100, icon)
    em = int(min(HDR_EM_MAX, math.floor(100.0 * maxw / max(1.0, g['x1'] - g['x0']))))
    while em > 20 and (lambda q: q['x1'] - q['x0'])(hdr_geom(h, em, icon)) > maxw:
        em -= 1
    return em


def gfx_build_header(h, g=None, mode='above'):
    """v8g Seller-Tips header on ONE line: Montserrat Black caps, navy + orange (numbers / last word) with a thick
    white outline and a soft dark shadow, a line-icon (or the orange TIP number badge) in front. Builds the sprite at
    the geometry g (hdr_geom), plus a letter-id map used to measure how much of each letter stays readable."""
    if g is None:
        em = hdr_em_fit(h, True)
        g = hdr_geom(h, em, em >= HDR_EM_MIN)
    em, f = g['em'], font('blk', g['em'])
    head, sw = g['head'], g['sw']
    txt = Image.new('RGBA', (g['bw'], g['bh']), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    toks = head.split(' ')
    has_num = any(re.search(r'\d', t_) for t_ in toks)
    colw = []
    for j, t_ in enumerate(toks):
        accent = bool(re.search(r'\d', t_)) if has_num else (j == len(toks) - 1)
        colw.append(ORANGE if accent else NAVY)
    base = g['oy'] + g['ch']
    lid = np.zeros((g['bh'], g['bw']), np.int16)
    wi, k = 0, 0
    pos = []
    for i, c_ in enumerate(head):
        if c_ == ' ':
            wi += 1
            continue
        pos.append((g['ox'] + g['adv'][i], c_, colw[wi]))
    for x, c_, col in pos:                                   # white outline first, then the fills on top
        d.text((x, base), c_, font=f, fill=WHITE + (255,), anchor='ls', stroke_width=sw, stroke_fill=WHITE + (255,))
    for x, c_, col in pos:
        d.text((x, base), c_, font=f, fill=col + (255,), anchor='ls')
        gm = Image.new('L', (g['bw'], g['bh']), 0)
        ImageDraw.Draw(gm).text((x, base), c_, font=f, fill=255, anchor='ls')
        k += 1
        lid[np.asarray(gm) > 128] = k
    if g['icon_px']:
        ip = g['icon_px']
        ix, iy = int(HDR_PAD + sw), int(g['oy'] + g['ch'] / 2.0 - ip / 2.0)
        if h.get('tip'):                                     # v8g tip badge: orange disc, white ring + number
            dd = ImageDraw.Draw(txt)
            r0 = ip / 2.0
            cxx, cyy = ix + r0, iy + r0
            dd.ellipse([cxx - r0 - sw * 0.7, cyy - r0 - sw * 0.7, cxx + r0 + sw * 0.7, cyy + r0 + sw * 0.7],
                       fill=WHITE + (255,))
            dd.ellipse([cxx - r0, cyy - r0, cxx + r0, cyy + r0], fill=ORANGE + (255,))
            dd.text((cxx, cyy + 0.03 * ip), str(h['tip'][0]), font=font('blk', ip * 0.66), fill=WHITE + (255,),
                    anchor='mm')
        else:
            wht = line_icon(h['icon'], ip, WHITE, sw=16)
            org = line_icon(h['icon'], ip, ORANGE, sw=8)
            txt.alpha_composite(wht, (ix, iy))
            txt.alpha_composite(org, (ix, iy))
    sh = _soft_shadow(txt.getchannel('A'), 10, 0.55, 6)
    full = Image.alpha_composite(sh, txt)
    h['seller'] = pil_to_pm(full)
    h['seller_xy'] = (g['sx'], g['sy'])
    bb = txt.getchannel('A').getbbox() or (0, 0, g['bw'], g['bh'])
    h['rect'] = (g['sx'] + bb[0], g['sy'] + bb[1], g['sx'] + bb[2], g['sy'] + bb[3])
    h['lid'] = lid
    h['letter_words'] = [l_[2] for l_ in g['letters']]
    h['letter_alnum'] = [l_[3].isalnum() for l_ in g['letters']]
    h['geom'] = g
    h['k'], h['hem'], h['kem'], h['mode'] = 1.0, em, 0, mode
    h['kspr'] = h['hspr'] = None
    return h


def hdr_letters_ok(hidden, words, alnum):
    """hidden: (frames, letters) share of each letter hidden behind him. A letter is hidden when < 60 % of it is
    visible. OK per frame when <= 10 % of the letters are hidden and every word stays readable (a word of 1-2
    letters may lose none, a longer word at most one)."""
    hid = hidden > (1 - HDR_LETTER_VIS) + 1e-9
    js = [j for j, a in enumerate(alnum) if a]
    if not js:
        return np.ones(hidden.shape[0], bool), np.zeros(hidden.shape[0])
    frac = hid[:, js].sum(1) / float(len(js))
    ok = frac <= HDR_HIDE_MAX + 1e-9
    byw = {}
    for j in js:
        byw.setdefault(words[j], []).append(j)
    for wi, jj in byw.items():
        ok &= hid[:, jj].sum(1) <= (1 if len(jj) >= 3 else 0)        # v8h: a 3+ letter word may lose one letter
    return ok, frac


def hdr_hidden_prof(g, profs):
    """planning estimate from the head-top profiles (first person row per column, per frame): share of each
    letter's cap box that lies behind him -> (frames, letters)."""
    ct, base = g['cap_top'], g['base']
    out = np.zeros((len(profs), len(g['letters'])), np.float32)
    for j, (x0, x1, wi, c_) in enumerate(g['letters']):
        a, b = int(max(0, x0)), int(min(W, math.ceil(x1)))
        if b <= a:
            continue
        p = profs[:, a:b].astype(np.float32)
        out[:, j] = (np.clip(base - np.maximum(ct, p), 0, None) / max(1.0, base - ct)).mean(1)
    return out


def hdr_profiles(P, upright):
    """v8g pre-pass: segment every output frame at 360x640 (same framing as the render) and keep, per column, the
    first row of his person mask = the top of his head / hair (full-res px; H = nobody there)."""
    key = tuple((round(z['t0'], 3), round(z['z'], 4), round(z.get('shift', 0), 1)) for z in P.zones)
    if getattr(P, 'hdr_prof_key', None) == key:
        return P.hdr_prof
    seg = Segmenter()
    nout = int(math.ceil(P.tl.dur * float(P.fps))) + 2
    prof = np.full((nout, 360), H, np.int16)
    if not seg.ok:
        log('    (header pre-pass: no segmenter (%s) - head top estimated from the face box)' % seg.err)
        for i in range(nout):
            f = face_out(P, i / float(P.fps), raw=True)
            if f is not None:
                ht = int(max(0, head_top(f) - 0.04 * (f[3] - f[1])))
                a_, b_ = int(max(0, (f[0] - 0.25 * (f[2] - f[0])) / 3)), int(min(360, (f[2] + 0.25 * (f[2] - f[0])) / 3))
                prof[i, a_:b_] = ht
        P.hdr_prof, P.hdr_prof_key = prof, key
        return prof
    lut, _ = P.grade
    rd = FrameReader(upright, (360, 640))
    seg_i, src_i, out_i = 0, 0, 0
    segs = P.tl.segs
    prev_src, prev_z = None, None
    rows = np.arange(640)[:, None]
    try:
        while seg_i < len(segs):
            fr = rd.read()
            if fr is None:
                break
            fa, fb = segs[seg_i]
            if src_i >= fa:
                t = out_i / float(P.fps)
                z = zone_at(P, t)
                if prev_src is not None and (src_i != prev_src + 1 or z is not prev_z):
                    seg.reset()
                prev_src, prev_z = src_i, z
                Mb, _ = xforms(P, t)
                Ms = Mb.copy()
                Ms[:, 2] /= 3.0
                img = cv2.LUT(cv2.warpAffine(fr, Ms, (360, 640), flags=cv2.INTER_LINEAR,
                                             borderMode=cv2.BORDER_REFLECT_101), lut)
                m = seg(img) > 0.5
                m[int(0.6 * 640):] = False
                has = m.any(0)
                first = np.where(has, m.argmax(0), 640)
                if out_i < nout:
                    prof[out_i] = np.minimum(first * 3, H).astype(np.int16)
                out_i += 1
                if src_i + 1 >= fb:
                    seg_i += 1
            src_i += 1
    finally:
        rd.close()
        seg.close()
    P.hdr_prof, P.hdr_prof_key = prof, key
    return prof


def _hdr_frames(P, t0, t1):
    fpsf = float(P.fps)
    fr = [i for i in range(int(math.floor(t0 * fpsf)), int(math.ceil(min(t1, P.speech_end) * fpsf)))
          if plan_at(P, i / fpsf) is None and 0 <= i < len(P.hdr_prof)]
    return fr


def hdr_try(P, h, t0, t1, cards_busy):
    """best one-line placement for frames t0..t1 -> (score, mode, geometry) or None."""
    frames = _hdr_frames(P, t0, t1)
    if not frames:
        g = hdr_geom(h, hdr_em_fit(h, True), True)
        return (g['em'], 'above', g)
    profs = np.repeat(P.hdr_prof[frames], 3, axis=1)[:, :W]
    best = None
    has_ic = bool(h.get('icon') or h.get('tip'))
    for icon in (((True,) if h.get('tip') else (True, False)) if has_ic else (False,)):   # a tip keeps its badge
        emw = hdr_em_fit(h, icon)
        if emw < HDR_EM_MIN:
            continue
        bonus = 10 if icon else 0
        for em in range(emw, HDR_EM_MIN - 1, -2):               # (a) fully above his head
            g = hdr_geom(h, em, icon, 'center')
            need = g['y_bot'] + HDR_ABOVE_GAP + 0.03 * g['bh']
            span = profs[:, int(max(0, g['x0'] - 6)):int(min(W, g['x1'] + 6))]
            if span.size and span.min() >= need:
                sc = em + bonus - HDR_MODE_COST['above']
                if best is None or sc > best[0]:
                    best = (sc, 'above', g)
                break
        for align in ('center', 'left', 'right'):              # (b) behind his head, (c) moved to a corner
            mode = 'behind' if align == 'center' else 'corner'
            for em in range(emw, HDR_EM_MIN - 1, -2):
                if best is not None and em + bonus - HDR_MODE_COST[mode] <= best[0]:
                    break
                g = hdr_geom(h, em, icon, align)
                if align != 'center' and g['x1'] - g['x0'] > HDR_MAXW - 40:
                    continue
                ok, _ = hdr_letters_ok(hdr_hidden_prof(g, profs), [l_[2] for l_ in g['letters']],
                                       [l_[3].isalnum() for l_ in g['letters']])
                if ok.all():
                    best = (em + bonus - HDR_MODE_COST[mode], mode, g)
                    break
    if os.environ.get('NR_HDR_DEBUG'):
        log('      hdr_try "%s" %.2f-%.2fs (%d frames, busy=%s): %s; head top min %d px, median %d px' % (
            h['headline'], t0, t1, len(frames), cards_busy, ('%s %dpx' % (best[1], best[2]['em'])) if best else 'NONE',
            int(profs.min()), int(np.median(profs.min(1)))))
    return best


def hdr_least_hidden(P, h, t0, t1):
    frames = _hdr_frames(P, t0, t1)
    profs = np.repeat(P.hdr_prof[frames], 3, axis=1)[:, :W] if frames else np.full((1, W), H)
    best = None
    for icon in ((True, False) if (h.get('icon') or h.get('tip')) else (False,)):
        for align in ('center', 'left', 'right'):
            g = hdr_geom(h, min(HDR_EM_MIN, hdr_em_fit(h, icon)), icon, align)
            hid = hdr_hidden_prof(g, profs)
            _, frac = hdr_letters_ok(hid, [l_[2] for l_ in g['letters']], [l_[3].isalnum() for l_ in g['letters']])
            sc = float(frac.max()) if len(frac) else 0.0
            if best is None or sc < best[0]:
                best = (sc, g, 'behind' if align == 'center' else 'corner')
    return best[1], best[2], best[0]


TITLE_T1 = 2.2                # v8i selfie cover title: on screen from frame 0 to 2.2 s (then a 4-frame fade)
TITLE_EM_MIN, TITLE_EM_MAX = 90, 130


def build_title(P):
    """v8i: the selfie hook - a big bold title (>= 90 px, 1-2 lines, his words) in the clearest area of the first
    2.2 s: above his head if it fits there, else in the band under his chin (4 % clear of his jaw) and above the
    captions; never in Instagram's zones. Shown from frame 0, so frame 0 is a cover."""
    P.title = None
    text = (P.title_text or '').upper().strip()
    if not text:
        return
    fpsf = float(P.fps)
    frames = list(range(0, int(TITLE_T1 * fpsf) + 1))
    fs = [face_out(P, i / fpsf, raw=True) for i in frames]
    fs = [f for f in fs if f]
    hdr_profiles(P, P.gfx_upright)
    prof = np.repeat(P.hdr_prof[[i for i in frames if i < len(P.hdr_prof)]], 3, axis=1)[:, :W]
    words = text.split()
    opts = [[text]]
    for k in range(1, len(words)):
        a_, b_ = words[:k], words[k:]
        if '·' in words and a_[-1] != '·' and b_[0] != '·':
            continue                                  # v8i: break only between facts ("3 BED · 2 BATH / 2 CAR")
        if re.search(r'\d', a_[-1]) and not re.search(r'\d', b_[0]):
            continue                                  # never split a number from its word
        if a_[-1] == '·':
            a_ = a_[:-1]
        if b_ and b_[0] == '·':
            b_ = b_[1:]
        if a_ and b_:
            opts.append([' '.join(a_), ' '.join(b_)])
    fb = max(f[3] + 0.08 * (f[3] - f[1]) for f in fs) if fs else 0.45 * H
    regions = []
    head_top = int(prof.min()) if prof.size else H
    regions.append(('top', IG_TOP * H + 14, head_top - 14, 0.05 * W, 0.95 * W))
    regions.append(('chest', fb + 0.04 * H, IG_BOTTOM * H - 10, 0.05 * W, IG_RIGHT * W - 16))   # captions wait
    best = None
    for lines in opts:
        for em in range(TITLE_EM_MAX, TITLE_EM_MIN - 1, -2):
            sw = max(7, int(round(0.10 * em)))
            ch = cap_h('blk', em)
            gap = 0.28 * em
            bw = max(tw('blk', l, em) for l in lines) + 2 * sw
            bh = len(lines) * ch + (len(lines) - 1) * gap + 2 * sw
            for name, y0, y1, xa, xb in regions:
                if bw <= xb - xa and bh <= y1 - y0:
                    sc = em + (6 if name == 'top' else 0) - (4 if len(lines) > 1 else 0)
                    if best is None or sc > best[0]:
                        best = (sc, lines, em, name, y0, y1, xa, xb, bw, bh, sw, ch, gap)
                    break
    if best is None:
        P.gfx_log.append('cover title "%s": no clear area for >= 90 px - hook box used (regions %s)' % (
            text, [(r[0], round(r[1]), round(r[2])) for r in regions]))
        return
    _, lines, em, name, y0, y1, xa, xb, bw, bh, sw, ch, gap = best
    PAD = 24
    img = Image.new('RGBA', (int(bw + 2 * PAD), int(bh + 2 * PAD + 0.2 * em)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font('blk', em)
    y = PAD + sw
    for ln in lines:
        lw = tw('blk', ln, em)
        x = PAD + (bw - lw) / 2.0
        toks = ln.split(' ')
        has_num = any(re.search(r'\d', t_) for t_ in toks)
        for j, t_ in enumerate(toks):
            col = ORANGE if (re.search(r'\d', t_) if has_num else j == len(toks) - 1) else NAVY
            d.text((x, y + ch), t_, font=f, fill=col + (255,), anchor='ls', stroke_width=sw,
                   stroke_fill=WHITE + (255,))
            x += f.getlength(t_ + ' ')
        y += ch + gap
    full = Image.alpha_composite(_soft_shadow(img.getchannel('A'), 12, 0.55, 7), img)
    cx = (xa + xb) / 2.0
    ty = y0 if name == 'top' else (y0 + y1 - bh) / 2.0
    sx, sy = cx - img.width / 2.0, ty - PAD
    bb = img.getchannel('A').getbbox()
    P.title = dict(spr=pil_to_pm(full), xy=(sx, sy), rect=(sx + bb[0], sy + bb[1], sx + bb[2], sy + bb[3]),
                   text=' / '.join(lines), em=em, where=name)
    P.gfx_log.append('cover title "%s": %d px, %s, %.0f-%.0f px high' % (' / '.join(lines), em,
                                                                        'above his head' if name == 'top'
                                                                        else 'under his chin', ty, ty + bh))


HDR_AUTO_MIN = 80            # v8i --headers auto: a header only when it fits big (>= 80 px) and fully above his head
SELFIE_FACE_H = 0.28         # face >= 28 % of the height = selfie framing


def hdr_try_big(P, h, t0, t1):
    """v8i: the biggest one-line header (>= 80 px) that sits fully ABOVE his head (never behind his hair) in every
    frame of the topic; None if there is no such place."""
    frames = _hdr_frames(P, t0, t1)
    if not frames:
        return None
    profs = np.repeat(P.hdr_prof[frames], 3, axis=1)[:, :W]
    has_ic = bool(h.get('icon') or h.get('tip'))
    for icon in (((True,) if h.get('tip') else (True, False)) if has_ic else (False,)):
        emw = hdr_em_fit(h, icon)
        for em in range(emw, HDR_AUTO_MIN - 1, -2):
            g = hdr_geom(h, em, icon, 'center')
            need = g['y_bot'] + HDR_ABOVE_GAP + 0.03 * g['bh']
            span = profs[:, int(max(0, g['x0'] - 6)):int(min(W, g['x1'] + 6))]
            if span.size and span.min() >= need:
                return g
    return None


def gfx_layout_headers(P, upright):
    """v8i: --headers on = v8h placement (every topic, 52-110 px); off = none; auto (default) = per topic, judged
    from this clip: a header only where a big (>= 80 px) one fits fully above his head; none in selfie framing (his
    face fills the top), none where photo cards / the floor plan carry the topic."""
    hm = getattr(P, 'headers_mode', 'auto')
    if hm == 'on':
        P.hdr_decisions = [(h.get('topic', h['headline']), 'ON', '--headers on') for h in P.gfx_heads]
        return gfx_layout_headers_v8h(P, upright)
    hdr_profiles(P, upright)
    if hm == 'off':
        P.hdr_decisions = [(h['headline'], 'OFF', '--headers off') for h in P.gfx_heads]
        P.gfx_heads = []
        return
    if not P.gfx_heads and getattr(P, 'hdr_decisions', None):
        return                                     # re-layout after all topics went OFF: keep the decisions
    out, dec = [], []
    seen = set()
    for h in P.gfx_heads:
        tp = h.get('topic', h['headline'])
        if tp in seen:
            continue
        seen.add(tp)
        h = dict(h, headline=tp, topic=tp, hidden=False, part=1)
        h['t0'] = h.get('orig_t0', h['t0'])
        dur = max(1e-3, h['t1'] - h['t0'])
        cov = sum(max(0.0, min(c['t1'], h['t1']) - max(c['t0'], h['t0'])) for c in P.gfx_cards) / dur
        if getattr(P, 'face_h', 0) >= SELFIE_FACE_H:
            dec.append((tp, 'OFF', 'selfie framing: his face fills the top of the frame (face %d %% of the height)'
                        % round(100 * P.face_h)))
            continue
        if cov > 0.5:
            dec.append((tp, 'OFF', 'photo cards / floor plan carry this topic (%d %% of it)' % round(100 * cov)))
            continue
        g = hdr_try_big(P, h, h['t0'], h['t1'])
        if g is None:
            dec.append((tp, 'OFF', 'no room for a >= %d px header fully above his head' % HDR_AUTO_MIN))
            continue
        gfx_build_header(h, g, 'above')
        out.append(h)
        dec.append((tp, 'ON', 'above his head, %d px' % g['em']))
    P.gfx_heads = sorted(out, key=lambda x: x['t0'])
    P.hdr_decisions = dec


def gfx_layout_headers_v8h(P, upright):
    """v8g: one-line headers placed from this clip's own head position. For each topic the longest stretch (from
    its start, ending on a cut) that ONE placement fits is found, then the next stretch, and so on - so a header
    only moves (on a cut) when his head really leaves it no room; pieces with the same placement are merged."""
    hdr_profiles(P, upright)
    out = []
    base = {}
    for h in P.gfx_heads:                                      # re-layout: put split parts back together
        h.setdefault('topic', h['headline'])
        k_ = (h['topic'], h.get('orig_t0', h['t0']))
        if k_ in base:
            base[k_]['t1'] = max(base[k_]['t1'], h['t1'])
        else:
            base[k_] = dict(h, t0=h.get('orig_t0', h['t0']), instant=h.get('orig_instant', h['instant']), part=1,
                            headline=h['topic'], hidden=False)
    for h in sorted(base.values(), key=lambda x: x['t0']):
        h['orig_t0'], h['orig_instant'] = h['t0'], h['instant']
        cuts = sorted(set([z['t0'] for z in P.zones] + list(P.tl.cut_points()) +
                          [c['t0'] for c in P.gfx_cards] + [c['t1'] for c in P.gfx_cards]))
        cut_b = [c for c in cuts if h['t0'] + 0.4 < c < h['t1'] - 0.4]
        if hdr_try(P, h, h['t0'], h['t1'], False) is None:      # v8h: it must move - on cuts, or (crossfading,
            grid = [h['t0'] + 0.5 * k for k in range(1, int((h['t1'] - h['t0']) / 0.5))]   # every 0.5 s) mid-shot
            cut_b = sorted(set(cut_b + [g for g in grid if all(abs(g - c) > 0.3 for c in cut_b)
                                        and h['t0'] + 0.4 < g < h['t1'] - 0.4]))
        bounds = [h['t0']] + cut_b + [h['t1']]
        pieces, i = [], 0
        while i < len(bounds) - 1:
            res, jj = None, None
            for j in range(len(bounds) - 1, i, -1):            # longest stretch first
                a, b = bounds[i], bounds[j]
                busy = any(c['t0'] < b and c['t1'] > a for c in P.gfx_cards)
                res = hdr_try(P, h, a, b, busy)
                if res is not None:
                    jj = j
                    break
            if res is None:
                pieces.append((bounds[i], bounds[i + 1], None))
                i += 1
            else:
                pieces.append((bounds[i], bounds[jj], res))
                i = jj
        merged = []
        for a, b, res in pieces:
            sig = None if res is None else (res[1], res[2]['em'], res[2]['align'], res[2]['icon'], round(res[2]['y_top']),
                                            res[2]['head'])
            if merged and sig is not None and merged[-1][3] == sig:
                merged[-1][1] = b
            else:
                merged.append([a, b, res, sig])
        for k, (a, b, res, sig) in enumerate(merged):
            on_cut = any(abs(a - c) < 1.5 / float(P.fps) for c in cuts)
            nxt_cut = k + 1 < len(merged) and any(abs(b - c) < 1.5 / float(P.fps) for c in cuts)
            hh = dict(h, t0=a, t1=b, instant=(h['instant'] if k == 0 else on_cut), part=k + 1,
                      fadein=(k > 0 and not on_cut), no_out=k + 1 < len(merged) and nxt_cut)
            if res is None:                                     # v8h: complete, at the top, 52 px, fewest letters
                g, mode, worst = hdr_least_hidden(P, hh, a, b)  # behind him; if even that hides > 10 % his head
                gfx_build_header(hh, g, mode)                   # fills the top of the frame: the header steps out
                if worst > HDR_HIDE_MAX:                        # for that moment (never shown unreadable)
                    hh['hidden'] = True
                    P.hdr_footage = getattr(P, 'hdr_footage', []) + [(h['headline'], round(a, 2), round(b, 2))]
                    P.gfx_log.append('header "%s" %.2f-%.2fs: his head fills the top of the frame (filmed that close) - '
                                     'header steps out for %.1f s' % (h['headline'], a, b, b - a))
                else:
                    hh['fail'] = True
                    P.gfx_log.append('header "%s" %.2f-%.2fs: 52 px, %.0f %% of the letters behind his head at worst'
                                     % (h['headline'], a, b, 100 * worst))
            else:
                gfx_build_header(hh, res[2], res[1])
            out.append(hh)
    P.gfx_heads = sorted(out, key=lambda x: x['t0'])


def draw_header(P, img, h, kf, ou, vis, bl, t, stats):
    """pop-in (85 % -> 106 % -> 100 %, 8 f); out fast (3 f); behind his head via the person mask (not in 'chest'
    mode). v8g: every settled frame measures, on the real mask, how many letters stay readable."""
    if h['instant']:
        s, a = 1.0, 1.0
    elif h.get('fadein'):                                        # v8h: the header moves mid-shot - 4-frame crossfade
        s, a = 1.0, clamp((kf + 1) / 4.0, 0, 1)
    else:
        f = max(0.0, kf)
        if f < 5:
            s = 0.85 + 0.21 * ease_out(f / 5.0)
        elif f < 8:
            s = 1.06 - 0.06 * ease_io((f - 5) / 3.0)
        else:
            s = 1.0
        a = clamp((kf + 1) / 3.0, 0, 1)
    if ou > 0:
        a *= 1 - ou
        s *= 1 - 0.05 * ou
    a *= vis
    if a <= 0.01:
        return
    spr = h['seller']
    x0, y0 = h['seller_xy']
    cx, cy = x0 + spr.shape[1] / 2.0, y0 + spr.shape[0] / 2.0
    m = getattr(P, 'cur_mask', None) if h.get('mode') != 'chest' else None
    if m is not None:
        y1 = int(min(H, y0 + spr.shape[0] * 1.1 + 20))
        keep = img[:y1].copy()
        bl.blit_scaled(img, spr, cx, cy, s, a, 'header')
        mm = m[:y1]
        img[:y1] = (keep.astype(np.float32) * mm + img[:y1].astype(np.float32) * (1 - mm)).astype(np.uint8)
    else:
        bl.blit_scaled(img, spr, cx, cy, s, a, 'header')
    if a * (1 - ou) > 0.05:
        stats['gfx'].append((t, 'header', h['rect'], h['headline']))
    if a > 0.99 and abs(s - 1) < 1e-3 and ou <= 0:               # v8g: readability on the real mask
        lid = h['lid']
        n = int(lid.max())
        hid = np.zeros(n, np.float32)
        if m is not None and n:
            X0, Y0 = int(round(x0)), int(round(y0))
            hh_, ww_ = lid.shape
            ya, yb, xa, xb = max(0, Y0), min(H, Y0 + hh_), max(0, X0), min(W, X0 + ww_)
            if yb > ya and xb > xa:
                sub = lid[ya - Y0:yb - Y0, xa - X0:xb - X0]
                pm = m[ya:yb, xa:xb, 0] > 0.5
                tot = np.bincount(lid.ravel(), minlength=n + 1)[1:].astype(np.float32)
                hc = np.bincount(sub[pm].ravel(), minlength=n + 1)[1:].astype(np.float32)
                hid = hc / np.maximum(tot, 1)
        ok, frac = hdr_letters_ok(hid[None, :], h['letter_words'], h['letter_alnum'])
        stats.setdefault('hdr_read', []).append((round(t, 3), h['headline'], h.get('mode'), int(h['hem']),
                                                 float(frac[0]), bool(ok[0])))


def gfx_header_bottom(P):
    return max([h['rect'][3] for h in P.gfx_heads if h.get('mode') != 'chest'], default=HDR_TOP + 140)


# ---- cards (photo) and the floor plan
def crop_borders(img, tol=14):
    """trim flat letterbox / pillarbox borders (e.g. listing-site bars)."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    ref = float(np.median([g[2, 2], g[2, -3], g[-3, 2], g[-3, -3]]))

    def flat(v):
        return v.std() < 6 and abs(v.mean() - ref) < tol

    y0, y1, x0, x1 = 0, g.shape[0], 0, g.shape[1]
    while y0 < y1 - 10 and flat(g[y0, x0:x1]):
        y0 += 1
    while y1 - 1 > y0 + 10 and flat(g[y1 - 1, x0:x1]):
        y1 -= 1
    while x0 < x1 - 10 and flat(g[y0:y1, x0]):
        x0 += 1
    while x1 - 1 > x0 + 10 and flat(g[y0:y1, x1 - 1]):
        x1 -= 1
    m = 2 if (x0 or y0 or x1 < g.shape[1] or y1 < g.shape[0]) else 0
    return img[y0 + m:y1 - m, x0 + m:x1 - m], (x0 + m, y0 + m, x1 - m, y1 - m)


def _tilt_h(w, h, ax, ay, f=1600.0):
    cx, cy = w / 2.0, h / 2.0
    rx, ry = math.radians(ax), math.radians(ay)
    src, dst = [], []
    for x, y in ((0, 0), (w, 0), (w, h), (0, h)):
        X, Y, Z = x - cx, y - cy, 0.0
        Y, Z = Y * math.cos(rx) - Z * math.sin(rx), Y * math.sin(rx) + Z * math.cos(rx)
        X, Z = X * math.cos(ry) + Z * math.sin(ry), -X * math.sin(ry) + Z * math.cos(ry)
        src.append((x, y))
        dst.append((cx + f * X / (f + Z), cy + f * Y / (f + Z)))
    return cv2.getPerspectiveTransform(np.float32(src), np.float32(dst)), dst


def _rr_mask(w, h, r, ss=4):
    m = Image.new('L', (w * ss, h * ss), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], r * ss, fill=255)
    return np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255.0


# ---- photo cards: split frame (card on navy above, his normal video below)
def gfx_prepare_card(P, c):
    if c['kind'] == 'photo':
        img = cv2.imread(c['image'])
        img, box = crop_borders(img)
        c['crop_box'] = box
        c['ar'] = img.shape[1] / float(img.shape[0])              # the photo's real shape
        sc = (0.92 * W * (1 + CARD_KB) * 1.15) / img.shape[1]
        if sc < 1:
            img = cv2.resize(img, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        c['photo'] = img
        c['focus'] = tuple(c['item'].get('focus', (0.5, 0.5)))
    else:
        prepare_plan(P, c)


_CMASK = {}


def _card_masks(cw, ch):
    """rounded mask, thin orange ring, soft dark shadow, soft orange glow."""
    key = (cw, ch)
    if key not in _CMASK:
        B = CARD_BORDER
        rr = _rr_mask(cw, ch, CARD_R, ss=2)
        inner = _rr_mask(cw - 2 * B, ch - 2 * B, CARD_R - B, ss=2)
        ring = rr.copy()
        ring[B:ch - B, B:cw - B] *= (1 - inner)
        pad = 56
        base = np.zeros((ch + 2 * pad, cw + 2 * pad), np.float32)
        base[pad:pad + ch, pad:pad + cw] = rr
        glow = cv2.GaussianBlur(base, (0, 0), 18) * 0.38
        sh = np.zeros_like(base)
        sh[pad + 16:pad + 16 + ch, pad:pad + cw] = rr
        sh = cv2.GaussianBlur(sh, (0, 0), 18) * 0.55
        _CMASK[key] = (rr, ring, sh, glow, pad)
        if len(_CMASK) > 60:
            _CMASK.pop(next(iter(_CMASK)))
    return _CMASK[key]


def face_seen_src(P, ts):
    """a face (even part of one at the edge) was detected near source time ts."""
    tt = P.track.t
    if not len(tt):
        return False
    k = int(np.searchsorted(tt, ts))
    best = min([j for j in (k - 1, k) if 0 <= j < len(tt)], key=lambda j: abs(tt[j] - ts))
    return abs(tt[best] - ts) <= 0.16 and bool(P.track.s[best][1])


def face_ok_src(P, ts):
    """his whole face is in the filmed frame at source time ts (nearest analysis sample)."""
    tt = P.track.t
    if not len(tt):
        return True
    k = int(np.searchsorted(tt, ts))
    best = min([j for j in (k - 1, k) if 0 <= j < len(tt)], key=lambda j: abs(tt[j] - ts))
    if abs(tt[best] - ts) > 0.16:
        return True
    f = P.track.s[best][1]
    return bool(f) and f['x'] >= 3 and f['x'] + f['w'] <= W - 3 and f['y'] >= 0 and f['y'] + f['h'] <= H


def face_in5(P, t):
    """his whole face is in the shot, its centre at least 5 % inside the frame (else 'away')."""
    ts = P.tl.o2s(min(t, P.tl.dur - 1e-3))
    if not face_seen_src(P, ts):
        return False
    f = face_out(P, t, raw=True)
    if f is None:
        return False
    cxf = (f[0] + f[2]) / 2.0
    return EDGE5 * W <= cxf <= (1 - EDGE5) * W


def face_any(P, t):
    """any detected face box at t (also part of a face at the edge), else None."""
    ts = P.tl.o2s(min(t, P.tl.dur - 1e-3))
    if not face_seen_src(P, ts):
        return None
    return face_out(P, t, raw=True)


def _grow(r, g):
    return (r[0] - g, r[1] - g, r[2] + g, r[3] + g)


def _hdr_bottom_at(P, t):
    hd = [h for h in P.gfx_heads if h['t0'] - 0.2 <= t < h['t1'] + 0.3 and h.get('mode') != 'chest']
    return max(h['rect'][3] for h in hd) + HDR_RISE if hd else TOP_SAFE


CARD_WMIN, CARD_WMAX, CARD_WT = 0.75, 0.80, 0.78    # v8g: photo cards 75-80 % of the frame width (78 % target,
                                                    # the 3D tilt adds ~1 %)
CARD_AR_MAX = 2.6                                   # the photo may be cropped up to this wide a shape to keep it big
CARD_MARGIN = 14                                    # px kept inside the Instagram lines (room for the tilt)
CARD_LEFT = 0.02 * W                                # a little left of centre (away from the right-side buttons)


def card_tab_h(P):
    em = max(60, min(P.cap_em, CARD_CAP_EM))
    return cap_h('blk', em) + 0.22 * em + 2 * 16 + 4


def card_geom(P, ar, top_min, bottom_max=None):
    """v8g card rectangle: 75-80 % wide, a little left of centre and clear of Instagram's right 12 %, bottom edge on
    the 85 % line (minus the tilt margin), never above top_min. The caption tab sits on the top edge, so the card
    starts 0.55 tab heights below top_min. The photo is cropped to the card's shape (up to 2.4:1) if it must be
    flatter to fit; None if even a 75 % wide 2.4:1 card does not fit."""
    bottom_max = IG_BOTTOM * H - CARD_MARGIN if bottom_max is None else bottom_max
    tab = card_tab_h(P)
    top_card = top_min + 0.55 * tab
    avail = bottom_max - top_card
    w = CARD_WT * W
    h_ = w / ar
    if h_ > avail:
        h_ = avail
        if w / max(1.0, h_) > CARD_AR_MAX:
            w = max((CARD_WMIN + 0.02) * W, min(w, CARD_AR_MAX * h_))   # >= 77 %: 75 % even after the 3D tilt
            if w / max(1.0, h_) > CARD_AR_MAX + 1e-6:
                return None
    x1 = min(W / 2.0 + w / 2.0 - CARD_LEFT, IG_RIGHT * W - CARD_MARGIN)
    x0 = x1 - w
    y1 = bottom_max
    y0 = y1 - h_
    return (x0, y0, x1, y1)


def cards_wide(P):
    """v8g: no zoom-in while a photo card is up - the card needs the room under his face."""
    changed = False
    for c in P.gfx_cards:
        if c['kind'] != 'photo':
            continue
        a, b = c['t0'] - 0.05, c['t1'] + 0.05
        new = []
        for z in P.zones:
            if z['t1'] <= a or z['t0'] >= b or z['z'] <= 1.0 + 1e-3:
                new.append(z)
                continue
            aa, bb = max(z['t0'], a), min(z['t1'], b)
            if aa - z['t0'] < 0.3:
                aa = z['t0']
            if z['t1'] - bb < 0.3:
                bb = z['t1']
            if aa > z['t0']:
                new.append(dict(z, t0=z['t0'], t1=aa))
            new.append(dict(z, t0=aa, t1=bb, z=1.0, level='WIDE'))
            if bb < z['t1']:
                new.append(dict(z, t0=bb, t1=z['t1']))
            changed = True
        P.zones = new
    if changed:
        merged = []
        for z in P.zones:
            if merged and abs(merged[-1]['z'] - z['z']) < 1e-3 and abs(merged[-1].get('shift', 0) - z.get('shift', 0)) < 1:
                merged[-1]['t1'] = z['t1']
            else:
                merged.append(z)
        P.zones = merged
        refresh_crops(P)
    return changed


def gfx_card_modes(P, c):
    """v8g: the card's 'shows'. Normal: a big card (75-80 % wide) under his face (4 % gap, caption tab on its top
    edge), bottom on the 85 % line. 'Away' (he turned out of the shot): the same size under the header over the
    real footage - it slides out BEFORE any part of his face enters its area. Shows change like a carousel."""
    fpsf = float(P.fps)
    n = max(1, int(math.ceil((c['t1'] - c['t0']) * fpsf)))
    ts = [c['t0'] + k / fpsf for k in range(n)]
    ok = [face_in5(P, t) for t in ts]
    anyf = [face_any(P, t) for t in ts]
    hb = max(_hdr_bottom_at(P, t) for t in ts) + 18
    ar = c['ar']
    gap4 = 0.05 * H                                          # 4 % + a margin for face-detection jitter
    tab = card_tab_h(P)
    c['tab_h'] = tab
    c['rect_a'] = card_geom(P, ar, hb) or card_geom(P, CARD_AR_MAX, hb)
    fs = [f for f, o in zip(anyf, ok) if o and f]
    c['rect_n'] = None
    if fs:
        a = np.array([f for f in anyf if f])                 # every face seen (also at the frame edge)
        fbox = float(np.percentile(a[:, 3], c.get('_fbox_pct', 100)))   # bottom of his face box (chin)
        c['face_span'] = (float(a[:, 1].min()), fbox)
        c['rect_n'] = card_geom(P, ar, fbox + gap4)
        if c['rect_n'] is None and c.get('_fbox_pct', 100) == 100:   # he leans in now and then: size the card
            fbox = float(np.percentile(a[:, 3], 75))                   # on 3/4 of the frames; it hides where it
            c['rect_n'] = card_geom(P, ar, fbox + gap4)                # would touch him
        c['place'] = 'under his face (4 %% gap), caption tab on the top edge' if c['rect_n'] else 'no room'
    if c['rect_n'] is None:
        if fs:
            P.gfx_log.append('card %s: no room for a 75 %% card under his face - shown only where he is out of '
                             'the shot' % os.path.basename(c['image']))
        c['rect_n'], c['place'] = c['rect_a'], ('away' if not fs else 'away only (no room under his face)')
        no_norm = bool(fs)
    else:
        no_norm = False
    c['pos'] = 'lower'
    if c.get('want_upper') and fs and not no_norm:                       # v9: upper - beside / above his head
        ht_ = min(head_top(f) for f in fs)
        ru = card_geom(P, ar, hb, bottom_max=ht_ - gap4)
        if ru is not None and ru[1] >= hb - 1:
            c['rect_n'], c['pos'] = ru, 'upper'
            c['place'] = 'above his head (upper position)'
    c['cap_a'] = c['rect_a'][1] - 0.05 * tab
    c['cap_n'] = c['rect_n'][1] - 0.05 * tab
    side = 1.0
    if fs:
        side = -1.0 if float(np.median([(f[0] + f[2]) / 2 for f in fs])) > W / 2 else 1.0
    ga = _grow(c['rect_a'], gap4)
    gn = _grow(c['rect_n'], gap4)
    gn_tab = (c['rect_n'][0], c['cap_n'] - 0.5 * tab - gap4, c['rect_n'][2], c['rect_n'][3])
    if c['pos'] == 'upper':
        gn_tab = gn
    away_ok = [(not o) and (f is None or not rect_hit(ga, f)) for o, f in zip(ok, anyf)]
    norm_ok = [(f is None or (not rect_hit(gn, f) and not rect_hit(gn_tab, f))) and not no_norm for f in anyf]
    want_away = [not o for o in ok]
    shows, k = [], 0
    IN, OUT = CARD_IN_F, CARD_OUT_F
    while k < n:
        if want_away[k] and away_ok[k]:
            j = k
            while j < n and want_away[j] and away_ok[j]:
                j += 1
            shows.append(['away', k, j])
            k = j
        else:
            k += 1
    segs, cur = [], 0
    for sh in shows:
        if sh[1] > cur:
            segs.append(['normal', cur, sh[1]])
        segs.append(sh)
        cur = sh[2]
    if cur < n:
        segs.append(['normal', cur, n])
    # a 'normal' run where the card would touch his face is not shown (split it where it clashes)
    segs2 = []
    for kind, a_, b_ in segs:
        if kind != 'normal':
            segs2.append([kind, a_, b_])
            continue
        q = a_
        while q < b_:
            if not norm_ok[q]:
                q += 1
                continue
            r = q
            while r < b_ and norm_ok[r]:
                r += 1
            segs2.append(['normal', q, r])
            q = r
    minlen = IN + OUT + int(0.25 * fpsf)                 # a show needs its swing in + out + a moment up
    segs = [s_ for s_ in segs2 if s_[2] - s_[1] >= minlen]
    out = []
    for i, (kind, a_, b_) in enumerate(segs):
        t0 = c['t0'] + a_ / fpsf
        t1 = c['t0'] + b_ / fpsf
        if i + 1 < len(segs) and segs[i + 1][1] == b_ and kind == 'normal':
            t1 = c['t0'] + segs[i + 1][1] / fpsf
        r_ = c['rect_a'] if kind == 'away' else c['rect_n']
        out.append(dict(kind=kind, t0=t0, t1=t1, rect=r_, cap=c['cap_a'] if kind == 'away' else
                        (None if c['pos'] == 'upper' else c['cap_n']),
                        cap_cx=(r_[0] + r_[2]) / 2.0, cap_w=(r_[2] - r_[0]) - 70, side=side))
    for i in range(1, len(out)):                  # overlap OUT frames: next one comes in while this one leaves
        if out[i]['t0'] - out[i - 1]['t1'] < 0.05:
            out[i]['t0'] = max(out[i - 1]['t0'] + 0.3, out[i - 1]['t1'] - OUT / fpsf)
    groups = []                                   # v8h: shows that touch (carousel) count as one stay on screen;
    for s_ in out:                                # a stay shorter than 2.0 s is not shown
        if groups and s_['t0'] <= groups[-1][-1]['t1'] + 1e-3:
            groups[-1].append(s_)
        else:
            groups.append([s_])
    out = [s_ for g_ in groups if g_[-1]['t1'] - g_[0]['t0'] >= CARD_MIN_ON - 1e-6 for s_ in g_]
    cover = sum(s_['t1'] - s_['t0'] for s_ in out)
    if os.environ.get('NR_CARD_DEBUG'):
        log('      card %s pct %s: n %d, face ok %d, rect_n %s, norm_ok %d, away_ok %d, segs %s, cover %.2f' % (
            os.path.basename(c['image']), c.get('_fbox_pct', 100), n, sum(ok), [round(v) for v in c['rect_n']],
            sum(norm_ok), sum(away_ok), segs2, cover))
    if cover < 0.5 * (c['t1'] - c['t0']) and c.get('_fbox_pct', 100) > 50 and fs:
        # v8g: he leans in now and then - size the card on fewer frames; it hides where it would touch him
        best_prev = (cover, out)
        c['_fbox_pct'] = {100: 75, 75: 50}.get(c.get('_fbox_pct', 100), 50)
        gfx_card_modes(P, c)
        if sum(s_['t1'] - s_['t0'] for s_ in c['shows']) >= best_prev[0]:
            return
        out = best_prev[1]
    c['shows'] = out
    c['away'] = [(s_['t0'], s_['t1']) for s_ in out if s_['kind'] == 'away']
    c['norm_clash'] = [round(t, 2) for t, o in zip(ts, norm_ok) if not o]
    lab = c['item'].get('label')
    c['label'] = None
    if lab:
        tl = gfx_time(P, lab.get('at') or c['item']['start'])
        c['label'] = dict(text=lab['text'], icon=lab.get('icon'), t=tl if tl is not None else c['t0'])


def card_shows(P, t):
    out = []
    for c in getattr(P, 'gfx_cards', []):
        if c['kind'] == 'photo':
            for s_ in c.get('shows', []):
                if s_['t0'] <= t < s_['t1']:
                    out.append((c, s_))
    return out


def show_uv(P, s_, t):
    fpsf = float(P.fps)
    return clamp((t - s_['t0']) * fpsf / CARD_IN_F, 0, 1), clamp((s_['t1'] - t) * fpsf / CARD_OUT_F, 0, 1)


def card_e(P, c, t):
    for s_ in c.get('shows', []):
        if s_['t0'] <= t < s_['t1']:
            ui, uo = show_uv(P, s_, t)
            return min(ui, uo)
    return 0.0


def card_f(P, c, t):
    for s_ in c.get('shows', []):
        if s_['t0'] <= t < s_['t1'] and s_['kind'] == 'away':
            return 1.0
    return 0.0


def card_rect(P, c, t):
    for s_ in c.get('shows', []):
        if s_['t0'] <= t < s_['t1']:
            return s_['rect']
    return c.get('rect_n')


def gfx_dy(P, t):
    """v8e: no band - the real frame is never moved."""
    return 0.0


def _gfx_dy0(P, t):
    return 0.0


def card_at(P, t):
    for c in getattr(P, 'gfx_cards', []):
        if c['kind'] == 'photo' and c['t0'] <= t < c['t1']:
            return c
    return None


def plan_at(P, t):
    for c in getattr(P, 'gfx_cards', []):
        if c['kind'] == 'plan' and c['t0'] <= t < c['t1']:
            return c
    return None


def plan_cover(P, t, panel=False):
    """the floor plan is a full-screen, opaque cut: 1 while it is up, else 0."""
    return 1.0 if plan_at(P, t) is not None else 0.0


def gfx_matrix(P, t):
    """v8d: only the header-band move (translation, bottom cropped); the real video is never split or shrunk."""
    if not getattr(P, 'gfx_ready', False):
        return None
    dy = gfx_dy(P, t)
    if dy < 0.5:
        return None
    return np.array([[1.0, 0, 0], [0, 1.0, dy]])


def gfx_frame(P, img, t):
    G = gfx_matrix(P, t)
    if G is None:
        return img
    return cv2.warpAffine(img, G, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def gfx_cap_mode(P, t):
    """None = normal caption under his chin; 'hide' while a card swings in / out; ('at', cy) = next to the card."""
    sh = card_shows(P, t)
    if not sh:
        return None
    if len(sh) > 1:
        return 'hide'
    c, s_ = sh[0]
    ui, uo = show_uv(P, s_, t)
    if ui < 0.999 or uo < 0.999:
        return 'hide'
    if s_['cap'] is None:
        return None
    cy = s_['cap']
    f = face_any(P, t)
    if f is not None and s_['kind'] == 'normal':              # v8h: when he leans closer, the tab slides down the
        tab = c.get('tab_h', card_tab_h(P))                  # card edge (at most until it hangs fully inside the
        need = f[3] + 0.08 * (f[3] - f[1]) + 0.04 * H + tab / 2.0 + 2    # card) so it keeps 4 % from his face as a
        cy = min(max(cy, need), s_['rect'][1] + tab / 2.0)    # detector sees it on the finished frame (jaw incl.)
        cy = min(s_['cap'] + 6 * math.ceil((cy - s_['cap']) / 6.0 - 1e-6), s_['rect'][1] + tab / 2.0)
    return ('at', cy, s_.get('cap_cx', CAP_CX), s_.get('cap_w', CAP_MAXW - 52))


# ---- drawing
_SCRIM = {}


def gfx_draw(P, img, t, out_i, bl, stats):
    """v8e: no navy band and no top scrim; the header (on its own soft pill) is always shown; cards float."""
    fpsf = float(P.fps)
    ti = getattr(P, 'title', None)
    if ti is not None and t < TITLE_T1 + 4 / fpsf:                  # v8i: the cover title (frame 0 on)
        a = 1.0 if t < TITLE_T1 else max(0.0, 1 - (t - TITLE_T1) * fpsf / 4.0)
        spr = ti['spr']
        bl.blit_scaled(img, spr, ti['xy'][0] + spr.shape[1] / 2.0, ti['xy'][1] + spr.shape[0] / 2.0, 1.0, a, 'title')
        if a > 0.05:
            stats['gfx'].append((t, 'title', ti['rect'], ti['text']))
    pc = plan_at(P, t)
    if pc is not None:
        draw_plan(P, img, t, pc, 1.0, bl, stats)
    vis = 0.0 if pc is not None else 1.0
    shown = []
    for k, h in enumerate(P.gfx_heads):
        if h.get('hidden'):
            continue
        if h['t0'] <= t < h['t1']:
            kf = (t - h['t0']) * fpsf
            if k and abs(P.gfx_heads[k - 1]['t1'] - h['t0']) < 1e-3 and not h['instant']:
                kf -= HDR_DELAY                                   # the old header starts leaving first
            shown.append((h, kf, 0.0))
        elif h['t1'] <= t < h['t1'] + HDR_OUT_F / fpsf and not h.get('no_out'):
            shown.append((h, 99, (t - h['t1']) * fpsf / HDR_OUT_F))
    if shown and vis > 0.004:
        for h, kf, ou in shown:
            hv = vis * hdr_yield(P, h, t)                         # v9: steps back while an explainer needs the top
            if hv > 0.02:
                draw_header(P, img, h, kf, ou, hv, bl, t, stats)
    if pc is None:
        for c, s_ in card_shows(P, t):                            # carousel: the leaving one first
            draw_card_show(P, img, t, c, s_, bl, stats)
        v9_draw(P, img, t, out_i, bl, stats)                      # v9 explainer (one at a time)
        v9b_draw_nametag(P, img, t, bl, stats)                    # v9b name tag


def _hdr_part(h, kf, lag, ou):
    if h['instant']:
        u = 1.0
    else:
        u = ease_out(clamp((kf - lag) / float(HDR_IN_F - 2 * HDR_LAG), 0, 1))
    dy = HDR_RISE * (1 - u) - 8 * ease_io(ou)
    return u * (1 - ou), dy


def ease_in(u):
    u = clamp(u, 0, 1)
    return u * u * u


def ease_out_back(u, s=1.7):
    u = clamp(u, 0, 1) - 1
    return 1 + u * u * ((s + 1) * u + s)


_LABEL = {}


def label_pill(text, icon):
    """orange pill, navy line-icon + his words."""
    key = (text, icon)
    if key not in _LABEL:
        em = 42
        f = font('b', em)
        tw_ = f.getlength(text)
        ic = 34 if icon else 0
        pw, ph = int(tw_ + 44 + (ic + 12 if icon else 0)), 62
        im = Image.new('RGBA', (pw + 30, ph + 30), (0, 0, 0, 0))
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([15, 15, 15 + pw, 15 + ph], ph // 2, fill=255)
        im = Image.alpha_composite(im, _soft_shadow(m, 6, 0.45, 4))
        pill = Image.new('RGBA', im.size, ORANGE + (255,))
        pill.putalpha(m)
        im = Image.alpha_composite(im, pill)
        x = 15 + 22
        if icon:
            li = line_icon(icon, ic, NAVY, sw=8)
            im.alpha_composite(li, (int(x), int(15 + (ph - ic) / 2)))
            x += ic + 12
        ImageDraw.Draw(im).text((x, 15 + ph / 2.0 + 1), text, font=f, fill=NAVY + (255,), anchor='lm')
        _LABEL[key] = np.asarray(im, np.float32) / 255.0
        a = _LABEL[key]
        a = np.dstack([a[..., 2] * a[..., 3] * 255, a[..., 1] * a[..., 3] * 255, a[..., 0] * a[..., 3] * 255, a[..., 3]])
        _LABEL[key] = a.astype(np.float32)
    return _LABEL[key]


def _count_text(text, u):
    m = re.match(r'^(\d+)(.*)$', text)
    if not m or u >= 1 or int(m.group(1)) < 10:
        return text
    return '%d%s' % (int(round(int(m.group(1)) * ease_out(u))), m.group(2))


def draw_card_show(P, img, t, c, s_, bl, stats):
    """v8e: the card swings in from the side (3D flip rotateY 70 -> 0 with a spring overshoot, growing shadow,
    light sweep, 12 f), slow push-in + slight parallax while up, label pill on its corner when he says the words,
    exits by sliding / flipping out to the other side (8 f)."""
    fpsf = float(P.fps)
    ui, uo = show_uv(P, s_, t)
    r = s_['rect']
    cw = int(round((r[2] - r[0]) / 4.0) * 4)
    ch = int(round((r[3] - r[1]) / 4.0) * 4)
    ph = c['photo']
    p = clamp((t - c['t0']) / max(0.1, c['t1'] - c['t0']), 0, 1)
    z = 1 + CARD_KB * ease_io(p)
    asp = cw / float(ch)
    sw, sh = ph.shape[1], ph.shape[0]
    bw, bh = (sw, sw / asp) if sw / float(sh) < asp else (sh * asp, sh)
    cw_, ch_ = bw / z, bh / z
    fx, fy = c['focus']
    side = s_['side']
    par = (1 - ease_out(ui)) * 0.05 * side + (p - 0.5) * 0.035   # parallax: content lags the card's swing
    cx_ = clamp(fx * sw + par * sw, cw_ / 2, sw - cw_ / 2)
    cy_ = clamp(fy * sh + (p - 0.5) * 0.02 * sh, ch_ / 2, sh - ch_ / 2)
    sx = cw_ / cw
    M = np.array([[sx, 0, cx_ - cw_ / 2], [0, sx, cy_ - ch_ / 2]], np.float32)
    content = cv2.warpAffine(ph, M, (cw, ch), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                             borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if 0.25 < ui < 1.0:                                           # quick light sweep across the photo
        q = (ui - 0.25) / 0.75
        xx = np.arange(cw, dtype=np.float32)[None, :] + 0.45 * np.arange(ch, dtype=np.float32)[:, None]
        band = np.exp(-((xx - (q * 1.6 - 0.3) * (cw + 0.45 * ch)) / 70.0) ** 2) * 0.45 * math.sin(math.pi * q)
        content = content + (255 - content) * band[..., None]
    rr, ring, sh_, glow, pad = _card_masks(cw, ch)
    Hc, Wc = ch + 2 * pad, cw + 2 * pad
    can = np.zeros((Hc, Wc, 4), np.float32)
    og = np.array(ORANGE[::-1], np.float32)
    sa = 0.35 + 0.65 * ease_out(ui)                               # shadow grows as it lands
    can[..., :3] = glow[..., None] * og
    can[..., 3] = np.maximum(glow, sh_ * sa)
    can[..., :3] *= (glow / np.maximum(can[..., 3], 1e-4))[..., None]
    reg = can[pad:pad + ch, pad:pad + cw]
    rr3, ring3 = rr[..., None], ring[..., None]
    col = content * (1 - ring3) + og * ring3
    reg[..., :3] = col * rr3 + reg[..., :3] * (1 - rr3)
    reg[..., 3:] = rr3 + reg[..., 3:] * (1 - rr3)
    lab = c.get('label')
    if lab and t >= lab['t'] - 0.02:                              # label pill pops onto the card's corner
        k = (t - lab['t']) * fpsf
        sp = 1.12 * ease_out(k / 4.0) if k < 4 else (1.12 - 0.12 * ease_io((k - 4) / 3.0) if k < 7 else 1.0)
        txt = _count_text(lab['text'], k / 14.0)
        pl = label_pill(txt, lab['icon'])
        if sp > 0.05:
            if abs(sp - 1) > 1e-3:
                pl = cv2.resize(pl, None, fx=sp, fy=sp, interpolation=cv2.INTER_LINEAR)
            hh, ww = pl.shape[:2]
            x0, y0 = pad + 14, max(pad + 14, pad + ch - hh - 14)     # v8g: bottom-left corner (tab on the top edge)
            x1, y1 = min(Wc, x0 + ww), min(Hc, y0 + hh)
            sub = pl[:y1 - y0, :x1 - x0]
            reg2 = can[y0:y1, x0:x1]
            reg2[:] = sub + reg2 * (1 - sub[..., 3:4])
    # motion: swing in from the side with a 3D flip + spring; out to the other side
    entry = c.get('entry', 'flip')
    popk = 1.0
    if entry == 'slide' and ui < 1.0:                             # v9: slides in from the left, no turn
        off, roty = -(1 - ease_out(ui)) * 0.70 * W, 0.0
    elif entry == 'pop' and ui < 1.0:                             # v9: scale-pop in place (never past its rect)
        off, roty, popk = 0.0, 0.0, 0.55 + 0.45 * ease_out(ui)
    elif ui < 1.0:                                                # v8g: in from the LEFT (never through the
        e = ease_out_back(ui, 1.9)                                # right-side button area); the spring is in
        off = -(1 - min(e, 1.0)) * 0.85 * W                       # the flip only, so it never overshoots right
        roty = -70.0 * (1 - e)
    elif entry == 'pop':                                          # v9 pop out: shrinks + fades
        q = ease_in(1 - uo) if uo < 1.0 else 0.0
        off, roty, popk = 0.0, 0.0, 1.0 - 0.4 * q
    elif entry == 'slide':
        q = ease_in(1 - uo) if uo < 1.0 else 0.0
        off, roty = -q * 0.30 * W, 0.0
    else:                                                         # out: flips away to the left and fades
        q = ease_in(1 - uo) if uo < 1.0 else 0.0
        off = -q * 0.30 * W
        roty = 75.0 * q
    Ht, corners = _tilt_h(Wc, Hc, CARD_TILT[0], CARD_TILT[1] + roty)
    E = int(0.22 * max(cw, ch)) + 40                             # v8g: room so the near edge is never clipped
    Ht = np.array([[1, 0, E], [0, 1, E], [0, 0, 1]], np.float64) @ Ht
    can = cv2.warpPerspective(can, Ht, (Wc + 2 * E, Hc + 2 * E), flags=cv2.INTER_LINEAR, borderValue=0)
    inner = cv2.perspectiveTransform(np.float32([[[pad, pad]], [[pad + cw, pad]], [[pad + cw, pad + ch]],
                                                 [[pad, pad + ch]]]), Ht)[:, 0]
    ix0, iy0 = inner.min(0)
    ix1, iy1 = inner.max(0)
    iw, ih = max(1.0, ix1 - ix0), max(1.0, iy1 - iy0)
    ks = min(1.0, cw / iw, ch / ih) * popk                       # v8g: the turning card never grows past its
    cx, cy = (r[0] + r[2]) / 2.0 + off, (r[1] + r[3]) / 2.0      # rectangle (face gap + 85 % line kept)
    Wt, Htt = can.shape[1], can.shape[0]
    scx, scy = cx - ((ix0 + ix1) / 2.0 - Wt / 2.0) * ks, cy - ((iy0 + iy1) / 2.0 - Htt / 2.0) * ks
    a = min(1.0, ui * 3.0) * (1.0 - 0.85 * (ease_in(1 - uo) if uo < 1.0 else 0.0))
    bl.blit_scaled(img, can, scx, scy, ks, a, 'card')
    br = (cx - iw * ks / 2.0, cy - ih * ks / 2.0, cx + iw * ks / 2.0, cy + ih * ks / 2.0)
    full = ui >= 1 and uo >= 1
    stats['gfx'].append((t, 'card' if full else 'card-move', br, os.path.basename(c['image'])))
    # pointer: a thin orange line + dot from the card to the side of the frame nearest him
    if full and s_['kind'] == 'normal' and c.get('pos') != 'upper':
        kf = (t - s_['t0']) * fpsf - CARD_IN_F
        pu = ease_out(clamp(kf / 6.0, 0, 1))
        rs = -side                                                # his side of the frame
        sx0 = (r[2] - 18) if rs > 0 else (r[0] + 18)               # v8g: outside the caption tab
        sy0 = r[1]
        ex = (IG_RIGHT * W - 24) if rs > 0 else 40
        ey = r[1] - 96
        fa = face_any(P, t)
        if fa is not None and ey < fa[3] + 0.04 * H:                # never within 4 % of his face
            ey = fa[3] + 0.04 * H
        px_, py_ = sx0 + (ex - sx0) * pu, sy0 + (ey - sy0) * pu
        if pu > 0.02 and sy0 - ey >= 24:
            cv2.line(img, (int(sx0), int(sy0)), (int(px_), int(py_)), (255, 255, 255), 6, cv2.LINE_AA)
            cv2.line(img, (int(sx0), int(sy0)), (int(px_), int(py_)), tuple(int(v) for v in ORANGE[::-1]), 3, cv2.LINE_AA)
            cv2.circle(img, (int(px_), int(py_)), 11, (255, 255, 255), -1, cv2.LINE_AA)
            cv2.circle(img, (int(px_), int(py_)), 7, tuple(int(v) for v in ORANGE[::-1]), -1, cv2.LINE_AA)
            stats['gfx'].append((t, 'pointer', (min(sx0, px_) - 12, min(sy0, py_) - 12, max(sx0, px_) + 12,
                                                max(sy0, py_) + 12), os.path.basename(c['image'])))


def prepare_plan(P, c):
    """crop the floor plan to the drawing (address / title / disclaimer and page borders fall outside),
    white-out any "hide" boxes, scale to full width on a navy panel with a soft glow."""
    img = cv2.imread(c['image'])
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    for b in c['item'].get('hide', []):
        x0, y0, x1, y1 = [int(v) for v in b]
        img[y0:y1, x0:x1] = 255
        g[y0:y1, x0:x1] = 255
    page = (g > 235).mean(0) > 0.5
    xs = np.where(page)[0]
    px0, px1 = (int(xs.min()), int(xs.max())) if len(xs) else (0, g.shape[1] - 1)
    ink = ((g < 235).astype(np.uint8))
    ink[:, :px0] = 0
    ink[:, px1 + 1:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(ink, np.ones((31, 31), np.uint8)))
    if n <= 1:
        x0, y0, x1, y1 = px0, 0, px1, g.shape[0]
    else:
        i = 1 + int(np.argmax(st[1:, 4]))
        x0, y0, ww, hh = st[i][:4]
        x0, y0, x1, y1 = x0 + 15, y0 + 15, x0 + ww - 15, y0 + hh - 15
    m = 30
    x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(g.shape[1], x1 + m), min(g.shape[0], y1 + m)
    # anything else printed on the page (address, title, disclaimer) is outside the drawing component -> white
    keep = (lab == (1 + int(np.argmax(st[1:, 4])))) if n > 1 else np.ones_like(g, bool)
    crop = img[y0:y1, x0:x1].copy()
    other = (ink[y0:y1, x0:x1] > 0) & ~keep[y0:y1, x0:x1]
    crop[other] = 255
    c['crop_box'] = (int(x0), int(y0), int(x1), int(y1))
    cap_top = CAP_MAX_Y - P.gfx_cap_h - 4
    top = PLAN_TOP                                         # its glow stays below the top 200 px
    max_h = cap_top - 28 - top
    pw = PLAN_W
    ph = pw * crop.shape[0] / float(crop.shape[1])
    if ph > max_h:
        ph = max_h
        pw = ph * crop.shape[1] / float(crop.shape[0])
    pw, ph = int(round(pw)), int(round(ph))
    sc = pw / float(crop.shape[1])
    pl = cv2.resize(crop, (pw, ph), interpolation=cv2.INTER_AREA)
    pad = 60
    r = 26
    Wc, Hc = pw + 2 * pad, ph + 2 * pad
    rr = _rr_mask(pw, ph, r)
    spr = np.zeros((Hc, Wc, 4), np.float32)
    glow = np.zeros((Hc, Wc), np.float32)
    glow[pad:pad + ph, pad:pad + pw] = rr
    glow = cv2.GaussianBlur(glow, (0, 0), 26) * 0.55
    gcol = np.array([255, 225, 200], np.float32)            # light blue-white glow (BGR)
    spr[..., :3] = glow[..., None] * gcol
    spr[..., 3] = glow
    a = rr[..., None]
    reg = spr[pad:pad + ph, pad:pad + pw]
    reg[..., :3] = pl.astype(np.float32) * a + reg[..., :3] * (1 - a)
    reg[..., 3:] = a + reg[..., 3:] * (1 - a)
    c['panel'] = spr
    c['cx'], c['cy'] = W / 2.0, top + ph / 2.0
    c['rect'] = (c['cx'] - pw / 2.0, top, c['cx'] + pw / 2.0, top + ph)
    c['bottom'] = c['rect'][3]
    c['pad'] = pad
    hl = c['item'].get('highlight')
    c['hl'] = None
    if hl:
        box = hl['box'] if isinstance(hl, dict) else hl
        hx0, hy0, hx1, hy1 = [(v - o) * sc for v, o in zip(box, (x0, y0, x0, y0))]
        hx0, hy0, hx1, hy1 = hx0 + pad, hy0 + pad, hx1 + pad, hy1 + pad
        lw = 6
        e = 8
        w_, h_ = int(hx1 - hx0 + 2 * e), int(hy1 - hy0 + 2 * e)
        fill = _rr_mask(w_, h_, 12)
        inner = np.zeros_like(fill)
        inner[lw:h_ - lw, lw:w_ - lw] = _rr_mask(w_ - 2 * lw, h_ - 2 * lw, 8)
        ring = fill * (1 - inner)
        hs = np.zeros((h_, w_, 4), np.float32)
        al = np.maximum(ring, inner * 0.30)
        hs[..., 3] = al
        for k, v in enumerate(ORANGE[::-1]):
            hs[..., k] = v * al
        c['hl'] = dict(spr=hs, x=hx0 - e, y=hy0 - e, label=(hl.get('label') if isinstance(hl, dict) else None))
        c['hl_rect'] = (c['rect'][0] + hx0 - pad - e, c['rect'][1] + hy0 - pad - e,
                        c['rect'][0] + hx1 - pad + e, c['rect'][1] + hy1 - pad + e)
    bg = np.empty((H, W, 3), np.float32)
    bg[:] = np.array(NAVY[::-1], np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rad = np.exp(-(((xx - c['cx']) / 520.0) ** 2 + ((yy - c['cy']) / 640.0) ** 2))
    bg += rad[..., None] * (np.array(BLUE[::-1], np.float32) - bg) * 0.55
    c['bg'] = bg


def draw_plan(P, img, t, c, cover, bl, stats):
    """full screen and opaque, in and out on a cut; the room outline + soft fill fade in."""
    fpsf = float(P.fps)
    img[:] = c['bg']
    spr = c['panel']
    if c['hl'] is not None:
        hk = (t - c['t0'] - PLAN_HL_DELAY) * fpsf
        hu = ease_out(clamp(hk / PLAN_HL_F, 0, 1))
        if hu > 0.004:
            spr = spr.copy()
            hs = c['hl']['spr']
            x, y = int(round(c['hl']['x'])), int(round(c['hl']['y']))
            reg = spr[y:y + hs.shape[0], x:x + hs.shape[1]]
            a = hs[..., 3:4] * hu
            reg[..., :3] = hs[..., :3] * hu + reg[..., :3] * (1 - a)
            reg[..., 3:] = a + reg[..., 3:] * (1 - a)
            if hu > 0.99:
                stats['gfx_hl'] = stats.get('gfx_hl', 0) + 1
    bl.blit_scaled(img, spr, c['cx'], c['cy'], 1.0, 1.0, 'plan')
    stats['gfx'].append((t, 'plan', c['rect'], os.path.basename(c['image'])))


# ---- planning hooks
def gfx_filter_spoken(P):
    """v8g: with a plan, the spoken hero icons (features / numbers only, not generic words) and big words stay -
    a clip without photos keeps the full look - unless a card or the floor plan is up, or the header on screen
    already says the same thing (a TIP badge header replaces the "first / second / third" badge icon)."""
    busy = [(c['t0'] - 0.25, c['t1'] + 0.25) for c in P.gfx_cards]
    def hdr_at(t):
        return [h for h in P.gfx_heads if h['t0'] - 0.3 <= t < h['t1']]
    def stems(txt):
        return {stem(x) for x in re.findall(r'[a-z0-9]+', txt.lower()) if x not in STOPS and len(x) > 1}
    keep_v, dropped = [], []
    for g in P.visuals:
        c = g['chips'][0]
        why = None
        if c['prio'] >= 2:
            why = 'generic word'
        elif any(g['t0'] < b and g['t1'] > a for a, b in busy):
            why = 'card / plan on screen'
        else:
            for h in hdr_at(g['t0']):
                if stems(h['headline']) & (stems(c['label']) | stems(c['word'])) or \
                        (c['icon'].startswith('badge') and h.get('tip')) or \
                        (h.get('icon') and h['icon'] == {'bed': 'bed', 'bath': 'bath', 'car': 'car', 'pool': 'pool',
                                                         'kitchen': 'kitchen', 'ruler': 'expand', 'pin': 'map-pin',
                                                         'calendar': 'calendar', 'phone': 'phone', 'key': 'key',
                                                         'star': 'star', 'people': 'people', 'sun': 'sun'}.get(c['icon'])):
                    why = 'the header already says it'
        if why:
            dropped.append('icon "%s" (%s)' % (c['label'], why))
        else:
            keep_v.append(g)
    keep_b = []
    for b in P.bigwords:
        why = None
        if any(b['t0'] < y and b['t1'] > x for x, y in busy):
            why = 'card / plan on screen'
        elif any(stems(h['headline']) & stems(b['text']) for h in hdr_at(b['t0'])):
            why = 'the header already says it'
        if why:
            dropped.append('big word "%s" (%s)' % (b['text'], why))
        else:
            keep_b.append(b)
    P.visuals, P.bigwords = keep_v, keep_b
    if dropped:
        P.gfx_log.append('spoken extras left out: ' + '; '.join(dropped))
    if getattr(P, 'exp_on', False):                                    # v9: one thing at a time, only his words
        v9_filter_spoken(P)


def gfx_setup(P, G):
    """after the cut: resolve times, build sprites, prepare cards / plan; zooms anchored at the top of the frame."""
    P.gfx_cap_h = cap_h('blk', P.cap_em) + 0.22 * P.cap_em + 32
    heads, cards = schedule_graphics(P, G)
    v9_schedule(P, G)                                                   # v9 explainers (cards before them end first)
    for h in heads:
        gfx_build_header(h)
    for c in cards:
        gfx_prepare_card(P, c)
    P.gfx_on = bool(heads or cards or getattr(P, 'exps', None))
    band = np.empty((H, W, 3), np.float32)
    band[:] = np.array(NAVY[::-1], np.float32)
    P.gfx_band = band.astype(np.uint8)
    if P.gfx_on:
        P.gfx_top = True                       # punch-ins zoom from the top edge: his face moves DOWN, away from the header
        refresh_crops(P)


def gfx_limit_zones(P):
    """a punch-in never pushes his chin below the caption line (captions always under the chin)."""
    chin_max = CAP_MAX_Y - P.gfx_cap_h - 40
    for z in P.zones:
        fs = P.track.span(P.tl.o2s(z['t0']), P.tl.o2s(max(z['t0'], z['t1'] - 1e-3)))
        if not fs:
            continue
        chin = float(np.percentile([f['y'] + f['h'] for f in fs], 98))
        if any(f['x'] < EDGE5 * W or f['x'] + f['w'] > (1 - EDGE5) * W for f in fs):
            z['z'] = 1.0                                      # v8e: face near the edge - keep all of the shot
            continue
        zmax = chin_max / (chin * (1 + PUSH))
        if z['z'] > zmax + 1e-3:
            z['z'] = max(1.0, round(zmax, 3))
    refresh_crops(P)


def _head_pen(r, e):
    """how deep the rect reaches into his head ellipse (0 = clear)."""
    cx, top, rx, bot = e
    cy, ry = (top + bot) / 2.0, max(1.0, (bot - top) / 2.0)
    dx = clamp(cx, r[0], r[2]) - cx
    dy = clamp(cy, r[1], r[3]) - cy
    return max(0.0, 1.0 - math.sqrt((dx / rx) ** 2 + (dy / ry) ** 2))


def _cranium(e):
    """(centre x, hair top, half width, level of the brow) -> ellipse (cx, top, rx, bottom) of the top of his
    head, mirrored below the brow so the ellipse is centred at the brow."""
    cx, top, rx, brow = e
    return (cx, top, rx, brow + (brow - top))


def _rect_hits_head(r, e):
    """rect vs his head (ellipse: centre x, hair top, half width, chin)."""
    cx, top, rx, bot = e
    cy, ry = (top + bot) / 2.0, max(1.0, (bot - top) / 2.0)
    dx = clamp(cx, r[0], r[2]) - cx
    dy = clamp(cy, r[1], r[3]) - cy
    return (dx / rx) ** 2 + (dy / ry) ** 2 < 1.0


def gfx_prepare_layout(P, upright=None):
    """v8g: zooms limited (and off under a card), then the one-line headers placed from this clip's own head
    position (segmentation pre-pass), then the card shows."""
    P.gfx_ready = False
    gfx_limit_zones(P)
    cards_wide(P)
    exp_wide(P)                                                           # v9: steady framing under an explainer
    if getattr(P, 'title_text', None):
        title_wide(P)
    P.gfx_ready = True
    if upright is not None:
        P.gfx_upright = upright
    gfx_layout_headers(P, P.gfx_upright)
    prev_pos, k_ = None, 0
    for c in sorted(P.gfx_cards, key=lambda c: c['t0']):
        if c['kind'] == 'photo':
            c.pop('_fbox_pct', None)
            c['entry'] = CARD_ENTRIES[k_ % len(CARD_ENTRIES)]           # v9: 3D flip / slide / scale-pop in turn
            c['want_upper'] = getattr(P, 'exp_on', False) and prev_pos == 'lower'
            gfx_card_modes(P, c)
            prev_pos = c.get('pos', 'lower')
            k_ += 1
    P.gfx_wins = []
    if getattr(P, 'title_text', None):
        build_title(P)


def title_wide(P):
    """v8i: no zoom under the selfie cover title - his face stays as small as filmed, leaving the most room."""
    new = []
    for z in P.zones:
        if z['t0'] >= TITLE_T1 or z['z'] <= 1.0 + 1e-3:
            new.append(z)
            continue
        if z['t1'] <= TITLE_T1 + 0.3:
            new.append(dict(z, z=1.0, level='WIDE'))
        else:
            new.append(dict(z, t1=TITLE_T1, z=1.0, level='WIDE'))
            new.append(dict(z, t0=TITLE_T1))
    P.zones = new
    refresh_crops(P)


def gfx_after_layout(P):
    P.gfx_hvis_arr = None


def gfx_hvis(P, t):
    a = getattr(P, 'gfx_hvis_arr', None)
    if not a:
        return 1.0
    return a[int(clamp(round(t * float(P.fps)), 0, len(a) - 1))]


def gfx_plan_overlaps(P, t0, t1):
    return any(c['kind'] == 'plan' and c['t0'] < t1 and c['t1'] > t0 for c in getattr(P, 'gfx_cards', []))


def gfx_events(P):
    ev = []
    for h in getattr(P, 'gfx_heads', []):
        ev.append((h['t0'], 'header'))
    for c in getattr(P, 'gfx_cards', []):
        ev += [(c['t0'], c['kind'] + ' in'), (c['t1'], c['kind'] + ' out')]
        ev += [(x, 'card full/split') for ab in c.get('full', []) for x in ab]
        ev += [(x, 'card show') for s_ in c.get('shows', []) for x in (s_['t0'], s_['t1'])]   # in and out
    return ev


def gfx_word_check(P, G):
    """every word in the plan comes from what he says (transcript) or from facts the user gave."""
    vocab = set()
    for k, w in enumerate(P.words):
        c = w['w'].lower()
        vocab.add(_wcore(c))
        for part in re.split(r'[-\s]+', c):
            vocab.add(_wcore(part))
        if k:                                                    # "under cover" -> undercover
            vocab.add(_wcore(P.words[k - 1]['w']) + _wcore(c))
    facts = set()
    for f in G.get('facts', []):
        for part in re.split(r'[\s\-/]+', str(f).lower()):
            facts.add(_wcore(part))
    numw = {v: k for k, v in NUMW.items()}
    bad = []
    texts = [(h['kicker'] if not h['tip'] else '') + ' ' + h['headline'] for h in P.gfx_heads]
    hk = G.get('hook')
    if isinstance(hk, str) and hk.lower() not in ('header', 'none', 'off'):
        texts.append(hk)
    for c in P.gfx_cards:
        if c['item'].get('label'):
            texts.append(c['item']['label']['text'])
        hl = c['item'].get('highlight')
        if isinstance(hl, dict) and hl.get('label'):
            texts.append(hl['label'])
    for txt in texts:
        for tok in re.split(r'[\s·&+/|,!?:.]+', txt.lower()):
            tc = _wcore(tok)
            if not tc or tok in GFX_GLUE or tc in GFX_GLUE:
                continue
            ok = tc in vocab or tc in facts or any(len(tc) >= 3 and v.startswith(tc) for v in vocab)
            if not ok and re.fullmatch(r'\d+', tc):
                ok = (int(tc) in numw and numw[int(tc)] in vocab) or any(v.startswith(tc) for v in vocab)
            if not ok and tc in ('m²', 'm2', 'sqm'):
                ok = ('square' in vocab and any(v.startswith(('meter', 'metre')) for v in vocab)) or \
                    any(('m2' in v or 'm²' in v) for v in vocab)
            if not ok and re.fullmatch(r'(\d+)(m²|m2)', tc):
                ok = any(v.startswith(re.match(r'\d+', tc).group(0)) for v in vocab)
            if not ok:
                bad.append(tok)
    return bad


def gfx_sheet(path):
    """review sheet: every line-icon, a one-line topic header and a TIP badge header (v8g)."""
    cols, cell = 8, 130
    Wd = max(W, cols * cell + 40)
    nrow = (len(LINE_ICONS) + cols - 1) // cols                       # v9: 30 icons
    im = Image.new('RGB', (Wd, nrow * cell + 60 + 420), NAVY)
    d = ImageDraw.Draw(im)
    for i, k in enumerate(LINE_ICONS):
        x, y = 20 + (i % cols) * cell, 20 + (i // cols) * cell
        ic = line_icon(k, 70)
        im.paste(ic, (x + 30, y + 10), ic)
        d.text((x + cell / 2, y + 100), k, font=font('sb', 18), fill=WARM, anchor='mm')
    fr = np.zeros((420, Wd, 3), np.uint8)
    fr[:] = np.array(BLUE[::-1], np.uint8)
    bl = Blitter()
    for j, h in enumerate((dict(headline='3 BED · 2 BATH', icon='house', tip=None),
                           dict(headline='DECLUTTER FIRST', icon=None, tip=(1, 3)))):
        gfx_build_header(h)
        bl.blit(fr, h['seller'], h['seller_xy'][0], 20 + j * 200 - 0, 1.0, 'sheet')
    im.paste(Image.fromarray(fr[..., ::-1]), (0, nrow * cell + 40))
    im.save(path)
    return len(LINE_ICONS)


def font_em_ok(h):
    return h.get('kem', 0) >= HDR_KICK_MIN


def v8_checks(P, final, stats, line, log):
    if not getattr(P, 'gfx_on', False):
        return
    fpsf = float(P.fps)
    log('    --- v8d GRAPHICS PLAN ---')
    G = P.gfx_plan
    for m in P.gfx_log:
        log('    [INFO] ' + m)
    bad = gfx_word_check(P, G)
    line(not bad, 'graphics words come only from what he says (or the given facts)%s'
         % ((': NOT FOUND ' + ', '.join(sorted(set(bad)))) if bad else ''))
    log('    [INFO] topic headers: ' + '; '.join('%.2f-%.2fs "%s / %s" %d%% size' % (
        h['t0'], h['t1'], h['kicker'], h['headline'], round(100 * h['k'])) for h in P.gfx_heads))
    line(not P.opt.bg_pop, 'real background as filmed: no blur, no darkened copy, no cut-out of him (background pop '
                           'off, no matting, frame never moved to leave a gap)')
    for c in P.gfx_cards:
        it = c['item']
        d = c['t0'] - it['t_word']
        extra = ''
        if c['kind'] == 'photo':
            extra = ', floating %s' % c['place']
        after_title = getattr(P, 'title', None) is not None and d > 0 and abs(c['t0'] - (TITLE_T1 + 0.05)) <= 0.1
        line(abs(d) <= 0.2 or after_title, '%s "%s" starts %.2fs on "%s" (%+.2fs%s), until %.2fs%s' % (
            'photo card' if c['kind'] == 'photo' else 'floor plan (full screen, opaque, cut in / out)',
            os.path.basename(c['image']), c['t0'], it['start'], d,
            ', slid in early so it is complete before his face leaves the shot' if c.get('moved') else
            (', waits for the cover title (up to %.1f s)' % TITLE_T1 if after_title else ''), c['t1'], extra))
        if c['kind'] == 'plan':
            line(c['hl'] is not None and stats.get('gfx_hl', 0) > 0,
                 'floor plan cropped to the drawing %s (address / disclaimer outside), highlight "%s"' % (
                     c['crop_box'], (c['hl'] or {}).get('label') or '-'))
    # every frame: his whole face in the frame (or covered by a full graphic), nothing on it, no edge through it
    nfr = int(P.speech_end * fpsf)
    gfx_by_f = {}
    for t, kind, r, name in stats['gfx']:
        gfx_by_f.setdefault(int(round(t * fpsf)), []).append((kind, r, name))
    edges = {int(round(t * fpsf)): b for t, b in stats.get('edges', [])}
    tabs_ = {int(round(t * fpsf)) for t, r in stats.get('tab_draw', [])}
    caps = {int(round(t * fpsf)): r for t, r in stats.get('cap_draw', []) if int(round(t * fpsf)) not in tabs_}
    out_f, on_face, edge_f, cap_f, chin_f, away, head_f = [], [], [], [], [], [], []
    src_out, src_head = [], []
    hdr_gap, head_min = 1e9, 1e9
    for i in range(nfr):
        t = i / fpsf
        if plan_at(P, t) is not None:
            continue
        c = card_at(P, t)
        full = c is not None and card_e(P, c, t) > 0.999 and card_f(P, c, t) > 0.999
        if full:
            continue
        ok_src = face_ok_src(P, P.tl.o2s(min(t, P.tl.dur - 1e-3)))
        f = face_out(P, t)
        if c is not None and card_f(P, c, t) > 0.5:
            away.append(round(t, 2))                     # turned away / face at the edge: big card over the footage
            continue
        if not ok_src:                                   # v8g: he moved out of the shot in the footage itself
            src_out.append(round(t, 2))
            continue
        if f is None or f[0] < -2 or f[2] > W + 2 or f[1] < -2 or f[3] - CHIN_K * (f[3] - f[1]) > H + 2:
            out_f.append(round(t, 2))
            continue
        e_ = card_e(P, c, t) if c is not None else 0.0
        if e_ < 0.001 or e_ > 0.999:
            ref = 0.0
            room = f[1] - HAIR_K * (f[3] - f[1]) - ref
            head_min = min(head_min, room)
            if room < HEADROOM - 8 and zone_at(P, t)['z'] <= 1.0 + 1e-3:   # filmed that way: nothing to fix
                src_head.append(round(t, 2))
            elif room < HEADROOM - 8:
                head_f.append(round(t, 2))
        b = edges.get(i)
        if b is not None and f[1] < b < f[3]:
            edge_f.append(round(t, 2))
        for kind, r, name in gfx_by_f.get(i, []):
            if kind in ('header', 'plan'):                       # header: behind / above his head (own check)
                continue
            g4 = 0.04 * H - 2 if kind in ('card', 'card-move') else 0.0   # card keeps a 4 % gap from his face
            if rect_hit((r[0] - g4, r[1] - g4, r[2] + g4, r[3] + g4), f):
                on_face.append((round(t, 2), kind, name))
        cr = caps.get(i)
        if cr is not None:
            if rect_hit(cr, f):
                cap_f.append(round(t, 2))
            elif cr[1] > f[1] and cr[1] < f[3] + 10:
                chin_f.append(round(t, 2))
    def rng(xs):
        if not xs:
            return ''
        return ': %d frames, %s' % (len(xs), ', '.join('%.2f' % x for x in xs[:6]))
    line(not out_f, 'his whole face inside the frame in every frame our framing controls (outside the cards)%s'
         % rng(out_f))
    if src_out or src_head:
        log('    [INFO] filmed that way (not changed by the edit): %d frames where he turns / moves out of the shot, %d '
            'frames where the phone cut the top of his head (no zoom there)' % (len(src_out), len(src_head)))
    if away:
        log('    [INFO] %d frames under a photo card where he has turned the camera away (%.2f-%.2fs): the real footage '
            'is shown, crop held from the last good frame' % (len(away), away[0], away[-1]))
    line(not head_f, 'top of his head never cut: at least %dpx (3%%) above his hair, closest %dpx%s'
         % (HEADROOM, head_min if head_min < 1e8 else -1, rng(head_f)))
    # v8e: every topic shows its header; sizes; no navy strip; cards / pointer never on his face (every frame)
    seen = {}
    for t, kind, r, name in stats['gfx']:
        if kind == 'header':
            seen[name] = seen.get(name, 0) + 1
    topics = {}
    for h in P.gfx_heads:                                     # v8g: per topic (a header may step out on a stretch)
        tp = topics.setdefault(h.get('topic', h['headline']), [0.0, 0])
        tp[0] += (h['t1'] - h['t0']) * fpsf
        if not h.get('hidden'):
            tp[1] += seen.get(h['headline'], 0) if h['headline'] not in [x.get('topic') for x in P.gfx_heads
                                                                        if x is not h and x['headline'] == h['headline']] else 0
    vis_t = {}
    for t, kind, r, name in stats['gfx']:
        if kind == 'header':
            for h in P.gfx_heads:
                if h['headline'] == name and h['t0'] - 0.01 <= t < h['t1'] + 0.2:
                    vis_t[h.get('topic', name)] = vis_t.get(h.get('topic', name), 0) + 1
                    break
    yf = {}
    for h in P.gfx_heads:                                     # v9: stepped back for an explainer
        for a_, b_ in h.get('yields', []):
            yf[h.get('topic', h['headline'])] = yf.get(h.get('topic', h['headline']), 0) + \
                max(0.0, min(b_, h['t1']) - max(a_, h['t0'])) * fpsf
    miss = [tp for tp, (n, _) in topics.items() if vis_t.get(tp, 0) < 0.5 * (n - yf.get(tp, 0))
            - sum((min(c['t1'], 1e9) - c['t0']) * fpsf for c in P.gfx_cards if c['kind'] == 'plan')]
    line(not miss, 'a header is shown for every topic (%s)%s' % (', '.join('%s: %s %d/%d px' % (
        h['headline'], h['mode'], h['kem'], h['hem']) for h in P.gfx_heads), (' MISSING: ' + str(miss)) if miss else ''))
    line(not stats.get('edges'), 'no navy strip at the top (only the floor plan has a navy background)')
    log('    [INFO] one-line headers: %s' % '; '.join('"%s" %dpx %s%s' % (
        h['headline'], h['hem'], h.get('mode'), ' (%s)' % h['geom']['align'] if h.get('mode') == 'corner' else '')
        for h in P.gfx_heads))
    line(all(HDR_EM_MIN <= h['hem'] <= HDR_EM_MAX for h in P.gfx_heads),
         'every header on ONE line, %d-%d px (52-110), at the top: above / behind his head (<= 10 %% hidden) / in a corner '
         '(readability of every frame: final-render check)%s' % (min([h['hem'] for h in P.gfx_heads] or [0]),
                                                                 max([h['hem'] for h in P.gfx_heads] or [0]), ''))
    for hd_ in getattr(P, 'hdr_footage', []):
        log('    [INFO] header "%s" steps out %.2f-%.2fs: his head fills the top of the frame there (filmed that close) - '
            'footage' % hd_)
    ig = []
    for t, kind, r, name in stats['gfx']:
        if kind in ('card', 'header', 'pointer') and r[3] > IG_BOTTOM * H + 1:
            ig.append((round(t, 2), kind, 'bottom'))
        if kind in ('card', 'pointer') and r[2] > IG_RIGHT * W + 1 and r[3] > 0.45 * H and r[1] < 0.85 * H:
            ig.append((round(t, 2), kind, 'right'))
        if kind == 'header' and r[1] < IG_TOP * H:
            ig.append((round(t, 2), kind, 'top'))
    for i, cr in caps.items():
        if cr[2] > IG_RIGHT * W + 1 and cr[3] > 0.45 * H:
            ig.append((round(i / fpsf, 2), 'caption', 'right'))
    line(not ig, 'Instagram safe zones: header below the top 8 %%, cards / pointer / captions clear of the right 12 %% '
         '(45-85 %%) and above the bottom 15 %%%s' % ((': ' + str(ig[:6])) if ig else ''))
    hits = []
    for t, kind, r, name in stats['gfx']:
        if kind in ('card', 'card-move', 'pointer'):
            fa = face_any(P, t)
            g = 0.04 * H - 2 if kind in ('card', 'card-move') else 0.0          # v8g: 4 % also while moving
            if fa is not None and rect_hit(_grow(r, g), fa):
                hits.append((round(t, 2), kind, name))
    line(not hits, 'no card (in place: 4 %% gap; moving; pointer) touches his face - every card frame checked '
         '(%d frames)%s' % (sum(1 for x in stats['gfx'] if x[1] in ('card', 'card-move')), (': ' + str(hits[:6])) if hits else ''))
    sm = [round(100 * (s_['rect'][2] - s_['rect'][0]) / W, 1) for c in P.gfx_cards if c['kind'] == 'photo'
          for s_ in c.get('shows', [])]
    line(all(CARD_WMIN * 100 - 0.5 <= x <= CARD_WMAX * 100 + 0.5 for x in sm),
         'photo cards %s %% of the frame width (75-80 %%), a little left of centre' % '/'.join(map(str, sm)))
    ems = [c['em'] for c in P.caps] + [c2['em'] for c in P.caps for v in (c.get('_strip') or {}).values() for c2 in v]
    line(min(ems) >= 60, 'every caption >= 60 px (smallest %d px)' % min(ems))
    line(not on_face, 'no graphic on his face (every frame); header always above his face (closest %dpx; it dims if '
         'his face comes up to it)%s'
         % (hdr_gap if hdr_gap < 1e8 else -1, (': ' + str(on_face[:4])) if on_face else ''))
    line(not edge_f, 'the split-frame edge never crosses his face (every slide frame)%s' % rng(edge_f))
    line(not cap_f and not chin_f, 'captions never on his face, always under his chin (or in the navy strip under the '
                                   'card)%s' % rng(cap_f + chin_f))
    # v8d: cards vs header / captions, captions inside the safe area
    cc_hits, ch_hits, low = [], [], []
    for i, cr in caps.items():
        if cr[3] > 0.85 * H + 1:
            low.append(round(i / fpsf, 2))
        for kind, r, name in gfx_by_f.get(i, []):
            if kind in ('card', 'card-move') and rect_hit(r, cr):
                cc_hits.append(round(i / fpsf, 2))
    for i, items in gfx_by_f.items():
        cards = [r for k, r, n in items if k == 'card']
        hdrs = [r for k, r, n in items if k == 'header']
        if any(rect_hit(a, b) for a in cards for b in hdrs):
            ch_hits.append(round(i / fpsf, 2))
    line(not cc_hits, 'captions never overlap a photo card (on a card the caption is its title tab)%s' % rng(cc_hits))
    line(not ch_hits, 'no photo card over the header%s' % rng(ch_hits))
    line(not low, 'captions above the bottom 15 %% (Instagram)%s' % rng(low))
    for c in P.gfx_cards:
        if c['kind'] == 'photo':
            r = c['rect_n']
            log('    [INFO] card %s: %s, %d%% wide (%dx%d)%s' % (os.path.basename(c['image']), c['place'],
                round(100 * (r[2] - r[0]) / W), r[2] - r[0], r[3] - r[1],
                ('; big over the real footage %s' % ', '.join('%.2f-%.2fs' % ab for ab in c['away'])) if c['away'] else ''))
    hy = [c['text'] for c in P.caps if '-' in c['text']]
    short = [c['text'] for c in P.caps if len(c['text'].split()) <= 2]
    line(not hy and not short, 'captions: no hyphens, no one- or two-word lines left alone%s'
         % ((': ' + str((hy + short)[:5])) if (hy or short) else ''))


def export_v8_checks(P, final, outdir, stem):
    """v8g: general check frames (no fixed times): every header once settled, every card start / middle / end, the
    floor plan, the end card, plus one frame every 3 s - and a contact sheet."""
    fpsf = float(P.fps)
    paths = []

    def shot(name, t):
        p = os.path.join(outdir, '%s_%s.jpg' % (stem, name))
        run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % max(0.0, t), '-i', final, '-frames:v', '1', '-q:v', '2', p])
        paths.append((name, t, p))

    t = 0.0
    while t < P.total:
        shot('v8g_t%05.2f' % t, t)
        t += 3.0
    for k, c in enumerate(P.gfx_cards):
        nm = os.path.splitext(os.path.basename(c['image']))[0]
        if c['kind'] == 'plan':
            shot('v8g_plan_%s_%05.2f' % (nm, (c['t0'] + c['t1']) / 2), (c['t0'] + c['t1']) / 2)
            continue
        for j, s_ in enumerate(c.get('shows', [])):
            a = s_['t0'] + (CARD_IN_F + 1) / fpsf
            b = s_['t1'] - (CARD_OUT_F + 1) / fpsf
            for lab, tt in (('start', a), ('mid', (a + b) / 2), ('end', b)):
                if b > a:
                    shot('v8g_card%d%s_%s_%s_%05.2f' % (k + 1, 'abc'[j % 3], nm, lab, tt), tt)
    for k, h in enumerate(P.gfx_heads):
        nm = re.sub(r'[^A-Z0-9]+', '_', h['headline'].upper()).strip('_')[:24]
        shot('v8g_hdr%02d_%s' % (k + 1, nm), (h['t0'] if h['instant'] else h['t0'] + (HDR_IN_F + 2) / fpsf))
    shot('v8g_end_card', P.total - 0.3)
    if P.gfx_heads and P.gfx_heads[0]['instant']:
        cov = os.path.join(outdir, '%s_cover.jpg' % stem)
        run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.02', '-i', final, '-frames:v', '1', '-q:v', '2', cov])
        paths.append(('cover', 0, cov))
    ims = [(n, Image.open(p).resize((270, 480))) for n, _, p in paths if n != 'cover']
    if ims:
        cols = 6
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * 270, rows * 500), NAVY)
        d = ImageDraw.Draw(sheet)
        for i, (n, im) in enumerate(ims):
            x, y = (i % cols) * 270, (i // cols) * 500
            sheet.paste(im, (x, y))
            d.text((x + 4, y + 482), n.replace('v8g_', '')[:34], font=font('sb', 13), fill=WARM)
        sp = os.path.join(outdir, '%s_v8g_sheet.jpg' % stem)
        sheet.save(sp, quality=88)
        paths.append(('v8g sheet', 0, sp))
    return paths


def write_layout_report(P, stats, path):
    """v8g: where every header / card / end-card element went and why (JSON)."""
    hr = stats.get('hdr_read', [])
    heads = []
    for h in P.gfx_heads:
        rr = [x for x in hr if x[1] == h['headline'] and h['t0'] <= x[0] < h['t1'] + 1e-6]
        heads.append(dict(t0=round(h['t0'], 2), t1=round(h['t1'], 2), headline=h['headline'], mode=h.get('mode'),
                          align=h.get('geom', {}).get('align'), em=h.get('hem'), icon=h.get('icon'),
                          tip=h.get('tip'), rect=[round(v) for v in h['rect']], lines=1, flagged=bool(h.get('fail')),
                          frames_measured=len(rr), worst_hidden_pct=round(100 * max([x[4] for x in rr], default=0), 1),
                          frames_all_words_readable=sum(1 for x in rr if x[5])))
    cards = []
    for c in P.gfx_cards:
        if c['kind'] == 'plan':
            cards.append(dict(kind='plan', image=os.path.basename(c['image']), t0=round(c['t0'], 2),
                              t1=round(c['t1'], 2), crop=c.get('crop_box'), rect=[round(v) for v in c['rect']]))
            continue
        cards.append(dict(kind='photo', image=os.path.basename(c['image']), t0=round(c['t0'], 2), t1=round(c['t1'], 2),
                          place=c.get('place'), shows=[dict(kind=s_['kind'], t0=round(s_['t0'], 2),
                                                             t1=round(s_['t1'], 2), rect=[round(v) for v in s_['rect']],
                                                             width_pct=round(100 * (s_['rect'][2] - s_['rect'][0]) / W, 1),
                                                             tab_cy=round(s_['cap'])) for s_ in c.get('shows', [])]))
    rep = dict(version=VERSION, type=P.ctype, headers=heads, cards=cards,
               end_card=dict(rects={k: [round(v) for v in r] for k, r in (getattr(P, 'card_rects', None) or {}).items()},
                             face=[round(v) for v in P.end_face] if getattr(P, 'end_face', None) else None,
                             scale=round(getattr(P, 'end_scale', 1.0), 3)),
               log=getattr(P, 'gfx_log', []))
    json.dump(rep, open(path, 'w'), indent=1)
    return rep


def _norm_tokens(words):
    out = []
    for w in words:
        for t in re.split(r'[\s\-]+', w.lower()):
            t = re.sub(r"[^a-z0-9'²]", '', t)
            if not t:
                continue
            out.append(str(NUMW[t]) if t in NUMW else t)
    return out


def word_check(P, final, model_name):
    """v8g: transcribe the FINAL reel and confirm every kept word of his speech is in it, in order."""
    wav = os.path.join(os.path.dirname(final), '.final16.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-vn', '-ac', '1', '-ar', '16000', wav])
    got = transcribe(wav, model_name)
    os.remove(wav)
    ref = _norm_tokens([w['w'] for w in P.ref_words])
    hyp = _norm_tokens([w['w'] for w in got])
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    found = [False] * len(ref)
    for a, b, n in sm.get_matching_blocks():
        for q in range(n):
            found[a + q] = True
    for tag, i1, i2, j1, j2 in sm.get_opcodes():                 # near-misses ("innovated" ~ "renovated")
        if tag == 'replace':
            for q in range(i1, i2):
                if any(difflib.SequenceMatcher(None, ref[q], hyp[j]).ratio() >= 0.75 for j in range(j1, j2)):
                    found[q] = True
    missing = [ref[q] for q in range(len(ref)) if not found[q]]
    # v8g: a word the second transcription heard differently is still proven present when its whole sound is
    # inside the kept pieces of the edit (no cut inside it)
    fps_ = float(P.fps)
    keep_iv = [(a / fps_, b / fps_) for a, b in P.tl.segs]
    tok_src = []
    for w in P.ref_words:
        for _ in _norm_tokens([w['w']]):
            tok_src.append(w)
    kept_audio = [any(a - 1e-3 <= w.get('rs', w['s']) and w.get('re', w['e']) <= b + 1e-3 for a, b in keep_iv)
                  for w in tok_src]
    unheard = [(ref[q], round(tok_src[q]['s'], 2), kept_audio[q]) for q in range(len(ref)) if not found[q]]
    return dict(unheard=unheard, all_kept=all(kept_audio), cut_inside=[ref[q] for q in range(len(ref))
                                                                         if not kept_audio[q]],
                ref_words=len(P.ref_words), ref_tokens=len(ref), found=sum(found), missing=missing,
                final_transcript=' '.join(w['w'] for w in got))


def _lapvar(img):
    g = cv2.cvtColor(cv2.resize(img, (120, 150), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    return float(cv2.Laplacian(g, cv2.CV_64F).var())


def v8h_extra_checks(P, final, stats, gfx_by_f, caps_f, tabs, luma, sharp_s, line, log):
    """v8h final-render checklist lines: face sharpness vs the filmed frame, no flash, headers at the top, cards on
    screen >= 2.0 s, captions (size, height, orphans, spelling), audio gaps silent, background real."""
    fpsf = float(P.fps)
    ck = P.checklist
    # 1 sharp face: the same face crop in the filmed (upright) frame vs the final frame
    cap_ = cv2.VideoCapture(P.upright_path)
    ratios, soft_src, bad, rat_t = [], [], [], []
    for t, fb, crop in sharp_s:
        src_t = P.tl.o2s(t)
        cap_.set(cv2.CAP_PROP_POS_MSEC, src_t * 1000.0)
        ok, sf = cap_.read()
        if not ok:
            continue
        Mb, _ = xforms(P, t)
        Mi = cv2.invertAffineTransform(Mb)
        pts = cv2.transform(np.float32([[[fb[0], fb[1]]], [[fb[2], fb[3]]]]), Mi)[:, 0]
        sx0, sy0 = [int(max(0, v)) for v in pts[0]]
        sx1, sy1 = int(min(sf.shape[1], pts[1][0])), int(min(sf.shape[0], pts[1][1]))
        if sx1 - sx0 < 20 or sy1 - sy0 < 20:
            continue
        vs, vo = _lapvar(sf[sy0:sy1, sx0:sx1]), _lapvar(crop)
        ratios.append(vo / max(vs, 1e-6))
        rat_t.append(t)
        soft_src.append(vs)
        if vo / max(vs, 1e-6) < 0.45:
            bad.append(round(t, 2))
    cap_.release()
    med_src = float(np.median(soft_src)) if soft_src else 0
    line(not bad, 'FINAL render: his face as sharp as filmed in every 0.5 s frame (%d frames, sharpness kept %.0f-%.0f %%; '
         'no zoom / whip blur, no shake)%s' % (len(ratios), 100 * min(ratios or [1]), 100 * max(ratios or [1]),
                                              (': soft at ' + str(bad[:6])) if bad else ''))
    src_blur = [round(t, 2) for (t, _, _), v in zip(sharp_s, soft_src) if v < 0.35 * med_src]
    if src_blur:
        log('    [INFO] filmed with motion blur (phone moving) at %s - in the original footage' % src_blur[:8])
    ck['sharp'] = (not bad, '%d frames compared with the filmed frame, min %.0f %%' % (len(ratios), 100 * min(ratios or [1]))
                   + ('; footage itself blurred at %s' % src_blur[:4] if src_blur else ''))
    # 2 no flash: a jump up in brightness that falls back within 8 frames
    L = np.array(luma)
    keep_out = set()
    for c in P.gfx_cards:
        if c['kind'] == 'plan':
            for tt in (c['t0'], c['t1']):
                keep_out |= set(range(int(tt * fpsf) - 3, int(tt * fpsf) + 12))
    keep_out |= set(range(int(P.card_t0 * fpsf) - 3, len(L)))
    flashes = []
    for i in range(1, len(L) - 1):
        if i in keep_out:
            continue
        nxt = L[i + 1:i + 9]
        if L[i] - L[i - 1] > 18 and len(nxt) and (nxt.min() < L[i] - 14):
            flashes.append(round(i / fpsf, 2))
    line(not flashes,
         'FINAL render: no white / bright flash in any frame (brightness of all %d frames checked; only clean cuts%s)'
         % (len(L), ' and 4-frame crossfades' if stats.get('tr_frames') else '') + ((': ' + str(flashes[:6])) if flashes else ''))
    ck['flash'] = (not flashes, 'all %d frames; %d flashes' % (len(L), len(flashes)))
    # 3 headers at the top
    hd = [(t, r, n) for i_, items in gfx_by_f.items() for (k, r, n) in items if k == 'header' for t in [i_ / fpsf]]
    low = [(round(t, 2), n) for t, r, n in hd if r[1] < IG_TOP * H - 1 or r[3] > 0.25 * H]
    modes = sorted(set(h.get('mode') for h in P.gfx_heads))
    full = all(h['headline'] == h.get('topic', h['headline']) for h in P.gfx_heads)
    topics = sorted(set(h.get('topic', h['headline']) for h in P.gfx_heads))
    dec_ = getattr(P, 'hdr_decisions', None)
    plan_tp = ([tp for tp, onoff, _ in dec_ if onoff == 'ON'] if dec_ is not None else
               [it.get('headline') for it in (P.gfx_plan or {}).get('items', []) if it['type'] in ('header', 'tip')]
               if getattr(P, 'gfx_on', False) else [])          # v8i: a plan item whose words are not in this clip
    shown = {h.get('topic', h['headline']) for h in P.gfx_heads if not h.get('hidden')}
    missing = [x for x in plan_tp if x not in shown]
    last = max(P.gfx_heads, key=lambda h: h['t1']) if P.gfx_heads else None
    last_tp = None
    if dec_:
        last_tp = dec_[-1]
    to_end = (last is not None and last['t1'] >= P.speech_end - 0.1) or (last_tp is not None and last_tp[1] == 'OFF') \
        or not P.gfx_heads
    small = [h['headline'] for h in P.gfx_heads if getattr(P, 'headers_mode', 'auto') == 'auto' and
             (h['hem'] < HDR_AUTO_MIN or h.get('mode') != 'above')]
    low += [(0, 'auto header smaller than 80 px or not above his head: %s' % x) for x in small]
    line(not low and full and not missing and to_end and 'chest' not in modes,
         'FINAL render: every header at the top (8-25 %% of the height, never under his chin), one line, complete '
         '(%d topics, none shortened), each topic shown, the last up to the end card%s' % (
             len(topics), ('; ' + str(low[:4] + missing)) if low or missing else ''))
    rd_ = stats.get('hdr_read', [])
    for tp, onoff, why in (dec_ or []):
        log('    [INFO] header "%s": %s - %s' % (tp, onoff, why))
    # v8i hook: visible on frame 0 (cover), face sharp there
    f0 = [x for x in gfx_by_f.get(0, []) if x[0] in ('title',)]
    hook0 = bool(f0) or bool(getattr(P, 'hb', None) and getattr(P, 'hook_cover', False)) or \
        bool(getattr(P, 'hookbox', None) and P.hook_on)
    ti = getattr(P, 'title', None)
    t_face = [round(i_ / fpsf, 2) for i_, items in gfx_by_f.items() for (k, r, n) in items if k == 'title'
              and face_any(P, i_ / fpsf) is not None and rect_hit(r, face_any(P, i_ / fpsf))]
    t_zone = [] if ti is None else [z for z, bad_ in (('right 12 %', ti['rect'][2] > IG_RIGHT * W + 1 and
                                                       ti['rect'][3] > 0.45 * H and ti['rect'][1] < 0.85 * H),
                                                      ('top 8 %', ti['rect'][1] < IG_TOP * H),
                                                      ('bottom 15 %', ti['rect'][3] > IG_BOTTOM * H)) if bad_]
    s0 = [r_ for t_, r_ in zip(rat_t, ratios) if t_ < 0.01]
    okh = hook0 and not t_face and not t_zone and (not s0 or s0[0] >= 0.45)
    line(okh, 'FINAL render: hook on frame 0 (Instagram cover) - %s; face sharp on frame 0%s' % (
        ('cover title "%s" %d px %s' % (ti['text'], ti['em'], 'above his head' if ti['where'] == 'top' else
                                        'under his chin')) if ti else ('text behind his head "%s"' % P.hb['text']
                                                                       if getattr(P, 'hb', None) else 'hook box'),
        ('; ' + str(t_face[:3] + t_zone)) if t_face or t_zone else ''))
    ck['hook'] = (okh, ('title "%s" %d px, 0-%.1f s' % (ti['text'], ti['em'], TITLE_T1)) if ti else
                  ('"%s" behind his head from frame 0' % P.hb['text'] if getattr(P, 'hb', None) else 'hook box'))
    ck['headers'] = (not low and full and not missing and to_end and all(x[5] for x in rd_),
                     '%d topics, %d-%d px, %d settled frames all words readable' % (
                         len(topics), min([h['hem'] for h in P.gfx_heads] or [0]),
                         max([h['hem'] for h in P.gfx_heads] or [0]), len(rd_)))
    # 4 cards on screen >= 2.0 s
    runs = {}
    for i_ in sorted(gfx_by_f):
        for k, r, n in gfx_by_f[i_]:
            if k in ('card', 'card-move'):
                rr = runs.setdefault(n, [])
                if rr and i_ - rr[-1][1] <= 2:
                    rr[-1][1] = i_
                elif not rr or rr[-1][1] != i_:
                    rr.append([i_, i_])
    short = [(n, round((b - a + 1) / fpsf, 2)) for n, rr in runs.items() for a, b in rr if (b - a + 1) / fpsf < CARD_MIN_ON - 0.02]
    planned = [os.path.basename(c['image']) for c in P.gfx_cards if c['kind'] == 'photo']
    absent = [n for n in planned if n not in runs]
    line(not short and not absent, 'FINAL render: every photo card on screen >= 2.0 s each time (%s)%s' % (
        ', '.join('%s %s' % (n, '/'.join('%.1fs' % ((b - a + 1) / fpsf) for a, b in rr)) for n, rr in runs.items()) or 'no photos',
        ('; ' + str(short + absent)) if short or absent else ''))
    ck['cards_time'] = (not short and not absent, ', '.join('%s %s' % (n, '/'.join('%.1fs' % ((b - a + 1) / fpsf) for a, b in rr))
                                                             for n, rr in runs.items()) or 'no photos in this reel')
    # 5 captions
    ems = [c['em'] for c in P.caps]
    tab_ems = [c2['em'] for c in P.caps for v in (c.get('_strip') or {}).values() for c2 in v]
    mv_ = getattr(P, 'cap_moved', [])                                # v9: moved just below an explainer
    cys = [((r[1] + r[3]) / 2.0) / H for i_, r in caps_f.items() if i_ not in tabs
           and not any(a_ - 1e-3 <= i_ / fpsf < b_ for a_, b_ in mv_)]
    orph = [c['text'] for c in P.caps if sum(cap_dw(P, q) for q in c['words']) <= 2 and not c.get('alone_ok')]
    txt = ' '.join(c['text'] for c in P.caps)
    bad_sp = [w for w in re.findall(r"[A-Za-z']+", txt) if w.lower() in UMESH - {'umesh'} or w.lower() == 'reality']
    hyph = [w for w in txt.split() if '-' in w]
    okc = (min(ems + tab_ems or [60]) >= 60 and (not cys or (min(cys) >= 0.74 - 1e-3 and max(cys) <= 0.80 + 1e-3))
           and not orph and not bad_sp and not hyph)
    line(okc, 'FINAL render: captions %d-%d px (tab %s px), centre %.1f-%.1f %% of the height (74-80 %%) or on the card '
         'tab (or moved just below an explainer, v9), no orphan (1-2 word) phrase, no hyphen, names spelled right%s' % (
             min(ems or [0]), max(ems or [0]), ('%d-%d' % (min(tab_ems), max(tab_ems))) if tab_ems else '-',
             100 * min(cys or [0]), 100 * max(cys or [0]),
             ('; orphans %s spelling %s hyphens %s' % (orph[:4], bad_sp[:4], hyph[:4])) if not okc else ''))
    ck['captions'] = (okc, '%d phrases, %d-%d px, centre %.1f-%.1f %%; orphans %d; "North Realty" / "Umesh" checked' % (
        len(P.caps), min(ems or [0]), max(ems or [0]), 100 * min(cys or [0]), 100 * max(cys or [0]), len(orph)))
    # 6 audio: gaps between words silent, end card silent
    wav = os.path.join(os.path.dirname(final), '.final_gap.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-vn', '-ac', '1', '-ar', '16000', wav])
    env = audio_env(wav)
    os.remove(wav)
    sp_env = env[:int(P.card_t0 * 100)]
    floor_ = float(np.percentile(sp_env, 10)) if len(sp_env) else -99      # the pauses between his words
    sp50 = float(np.median(sp_env)) if len(sp_env) else -20
    endseg = env[int((P.card_t0 + 0.3) * 100):int((P.total - 0.1) * 100)]
    end_lv = float(np.max(endseg)) if len(endseg) else -99
    oka = floor_ < -45 and sp50 - floor_ >= 25 and end_lv < -50
    nsfx = len(getattr(P, 'sfx_plan', []) or []) if P.opt.sfx else 0
    line(oka, 'FINAL render: audio = his voice + %d short sound effects (no music), background noise removed; the '
         'pauses go silent (quietest 10 %% at %.0f dBFS, %.0f dB under his voice), end card silent (max %.0f dBFS)'
         % (nsfx, floor_, sp50 - floor_, end_lv))
    gap95 = floor_
    ck['audio_gaps'] = (oka, 'pauses at %.0f dBFS (%.0f dB under the voice), end card max %.0f dBFS, %d SFX, no music'
                        % (floor_, sp50 - floor_, end_lv, nsfx))
    # 7 real background
    rb = (not P.opt.bg_pop) and all(t_[1] == 'xfade' for t_ in stats.get('tr_frames', []))
    line(rb, 'FINAL render: real background as filmed - never blurred, no cut-out (background pop off, no blur '
         'transitions); end card on the real last frame, darkened')
    ck['background'] = (rb, 'bg pop off, no blur transitions, end card darkened not blurred')


def verify_final(P, final, stats, outdir, stem, line, log):
    """v8g: check the FINAL render frame by frame - one frame every 0.5 s, every frame with a photo card / tab /
    pointer, every frame around a header change, and the end card. His face is detected again on the rendered
    pixels; the overlays are the exact rectangles drawn in those frames."""
    fpsf = float(P.fps)
    P.checklist = {}
    nfr = int(round(P.total * fpsf))
    gfx_by_f = {}
    for t, kind, r, name in stats['gfx']:
        gfx_by_f.setdefault(int(round(t * fpsf)), []).append((kind, r, name))
    caps_f = {}
    tabs = {int(round(t * fpsf)) for t, r in stats.get('tab_draw', [])}
    for t, r in stats.get('cap_draw', []):
        caps_f[int(round(t * fpsf))] = r
    hdr_f = {}
    for x in stats.get('hdr_read', []):
        hdr_f.setdefault(int(round(x[0] * fpsf)), []).append(x)
    want = set(range(0, nfr, max(1, int(round(0.5 * fpsf)))))
    want |= {i for i, items in gfx_by_f.items() if any(k in ('card', 'card-move', 'pointer') for k, _, _ in items)}
    want |= tabs
    want |= {i for i, items in gfx_by_f.items() if any(k == 'explainer' for k, _, _ in items) and i % 2 == 0}
    P.exp_face_final, P.exp_face_final_n = [], 0
    P.exp_body_final = []
    for h in P.gfx_heads:
        f0, f1 = int(round(h['t0'] * fpsf)), int(round(h['t1'] * fpsf))
        want |= set(range(max(0, f0 - 4), f0 + HDR_IN_F + 5)) | set(range(max(0, f1 - 2), f1 + HDR_OUT_F + 3))
    end0 = int(round(P.card_t0 * fpsf))
    want |= set(range(end0, nfr, max(1, int(round(0.25 * fpsf)))))
    want = sorted(i for i in want if 0 <= i < nfr)
    det = FaceDet((540, 960))
    rd = FrameReader(final, (540, 960))
    fails = dict(card_face=[], card_zone=[], card_width=[], tab_face=[], tab_edge=[], cap_face=[], cap_zone=[],
                 hdr_read=[], hdr_top=[], hdr_face=[], pointer_face=[], end=[])
    widths, n_card, n_hdr, sheet = [], 0, 0, []
    wset = set(want)
    i = 0
    luma = []
    sharp_s = []                                                     # (t, face crop of the final frame)
    while True:
        fr = rd.read()
        if fr is None:
            break
        luma.append(float(cv2.cvtColor(fr[::8, ::8], cv2.COLOR_BGR2GRAY).mean()))
        if i not in wset:
            i += 1
            continue
        t = i / fpsf
        f = det.detect(fr)
        if f is not None and i < end0 and plan_at(P, t) is None and i % max(1, int(round(0.5 * fpsf))) == 0:
            x0_, y0_ = int(max(0, f['x'] / 2)), int(max(0, f['y'] / 2))
            x1_, y1_ = int(min(540, (f['x'] + f['w']) / 2)), int(min(960, (f['y'] + f['h']) / 2))
            if x1_ - x0_ > 20 and y1_ - y0_ > 20:
                sharp_s.append((t, (f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h']), fr[y0_:y1_, x0_:x1_].copy()))
        face = (f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h']) if f else None
        if face is None and i < end0 and plan_at(P, t) is None:
            face = face_any(P, t)               # missed on the graded frame: the tracked face, only if one was seen
        items = gfx_by_f.get(i, [])
        for kind, r, name in items:
            if kind in ('card', 'card-move'):
                n_card += 1
                if face is not None and rect_hit(_grow(r, 0.04 * H - 2), face):
                    fails['card_face'].append((round(t, 2), name))
                if r[3] > IG_BOTTOM * H + 1 or (r[2] > IG_RIGHT * W + 1 and r[3] > 0.45 * H and r[1] < 0.85 * H):
                    fails['card_zone'].append((round(t, 2), name, [round(v) for v in r]))
                if kind == 'card':
                    wp = 100.0 * (r[2] - r[0]) / W
                    widths.append(wp)
                    P.card_widths = widths
                    if not (CARD_WMIN * 100 - 0.5 <= wp <= CARD_WMAX * 100 + 0.5):
                        fails['card_width'].append((round(t, 2), name, round(wp, 1)))
            elif kind == 'pointer':
                if face is not None and rect_hit(r, face):
                    fails['pointer_face'].append(round(t, 2))
            elif kind == 'explainer':                               # v9: face found again on the final frame
                P.exp_face_final_n += 1
                if f is not None and rect_hit(r, face):
                    P.exp_face_final.append((round(t, 2), name))
                fpd = stats.get('exp_fp', {}).get(i)
                if fpd is not None and not fpd[4] and not any(x[0] == round(t, 2) for x in P.exp_body_final):
                    nb_ = v9c_final_body(P, fr, fpd, t)      # v9c: his body found again on the final frame
                    if nb_ is not None:
                        P.exp_body_final.append((round(t, 2), name, nb_))
            elif kind == 'header':
                n_hdr += 1
                if r[1] < IG_TOP * H:
                    fails['hdr_top'].append((round(t, 2), name))
        for x in hdr_f.get(i, []):
            if not x[5]:
                fails['hdr_read'].append((round(t, 2), x[1], round(100 * x[4])))
            if x[2] == 'chest' and face is not None:
                hh = next((h for h in P.gfx_heads if h['headline'] == x[1] and h['t0'] <= t < h['t1'] + 0.2), None)
                if hh is not None and rect_hit(hh['rect'], face):
                    fails['hdr_face'].append((round(t, 2), x[1]))
        cr = caps_f.get(i)
        if cr is not None:
            if i in tabs:
                if face is not None and rect_hit(_grow(cr, 0.04 * H - 2), face):
                    fails['tab_face'].append(round(t, 2))
                cards_here = [r for k, r, _ in items if k == 'card']
                if cards_here and not any(r[1] - (cr[3] - cr[1]) <= cr[1] <= r[1] + 2 and cr[3] >= r[1]
                                          for r in cards_here):
                    fails['tab_edge'].append(round(t, 2))
            elif face is not None and rect_hit(cr, face):
                fails['cap_face'].append(round(t, 2))
            if cr[3] > IG_BOTTOM * H + 1 or (cr[2] > IG_RIGHT * W + 1 and cr[3] > 0.45 * H):
                fails['cap_zone'].append(round(t, 2))
        if i % max(1, int(round(0.5 * fpsf))) == 0:
            sheet.append((t, fr))
        i += 1
    rd.close()
    v8h_extra_checks(P, final, stats, gfx_by_f, caps_f, tabs, luma, sharp_s, line, log)
    rc = getattr(P, 'card_rects', {}) or {}
    ef = getattr(P, 'end_face', None)
    for k, r in rc.items():
        if k in ('bar', 'brand', 'tagline', 'headshot') and r[2] > IG_RIGHT * W + 1:
            fails['end'].append('%s right edge %d > 88 %%' % (k, r[2]))
        if r[3] > IG_BOTTOM * H + 1:
            fails['end'].append('%s below the 85 %% line' % k)
        if ef is not None and k in ('brand', 'tagline') and r[1] < ef[3]:
            fails['end'].append('%s top %d above his chin %d' % (k, r[1], ef[3]))
    line(not fails['card_face'] and not fails['card_zone'],
         'FINAL render: %d card frames (moving + in place) - never within 4 %% of his face, bottom on / above the 85 %% '
         'line, clear of the right 12 %%%s' % (n_card, (': ' + str((fails['card_face'] + fails['card_zone'])[:5]))
                                               if fails['card_face'] or fails['card_zone'] else ''))
    has_ph = any(c['kind'] == 'photo' for c in P.gfx_cards) if P.gfx_on else False
    line((widths or not has_ph) and not fails['card_width'], 'FINAL render: cards in place %.1f-%.1f %% of the frame width '
         '(75-80 %%, 3D tilt included)%s' % (min(widths or [0]), max(widths or [0]),
                                            (': ' + str(fails['card_width'][:5])) if fails['card_width'] else ''))
    line(not fails['tab_face'] and not fails['tab_edge'], 'FINAL render: the caption tab sits on the card\'s top '
         'edge in every card frame and keeps 4 %% from his face%s' % (
             (': ' + str((fails['tab_face'] + fails['tab_edge'])[:5])) if fails['tab_face'] or fails['tab_edge'] else ''))
    nh = len(stats.get('hdr_read', []))
    line(not fails['hdr_read'] and not fails['hdr_top'] and not fails['hdr_face'],
         'FINAL render: every header on one line, every word readable in all %d settled header frames (<= 10 %% of the '
         'letters behind his head, measured on the real mask), top below 8 %%%s' % (
             nh, (': ' + str((fails['hdr_read'] + fails['hdr_top'] + fails['hdr_face'])[:6]))
             if fails['hdr_read'] or fails['hdr_top'] or fails['hdr_face'] else ''))
    line(not fails['cap_face'] and not fails['cap_zone'] and not fails['pointer_face'],
         'FINAL render: captions / pointer never on his face, captions clear of the right 12 %% and the bottom 15 %%%s'
         % ((': ' + str((fails['cap_face'] + fails['cap_zone'] + fails['pointer_face'])[:6]))
            if fails['cap_face'] or fails['cap_zone'] or fails['pointer_face'] else ''))
    line(not fails['end'], 'FINAL render: end card - name / phone bar ends at %d px (<= %d, right 12 %% clear), logo '
         'and tagline below his face%s' % (rc.get('bar', (0, 0, 0, 0))[2], IG_RIGHT * W,
                                           (': ' + '; '.join(fails['end'])) if fails['end'] else ''))
    log('    [INFO] final render checked: %d frames (every 0.5 s, every card / tab / pointer frame, every header change, '
        'end card)' % len(want))
    cols, rows_ = 8, 5                                                     # contact sheets, one frame every 0.5 s
    sp = []
    for k0 in range(0, len(sheet), cols * rows_):
        part = sheet[k0:k0 + cols * rows_]
        im = Image.new('RGB', (cols * 180, ((len(part) + cols - 1) // cols) * 340), NAVY)
        d = ImageDraw.Draw(im)
        for q, (t, fr) in enumerate(part):
            x, y = (q % cols) * 180, (q // cols) * 340
            im.paste(Image.fromarray(cv2.cvtColor(cv2.resize(fr, (180, 320), interpolation=cv2.INTER_AREA),
                                                  cv2.COLOR_BGR2RGB)), (x, y))
            d.text((x + 4, y + 322), '%.1fs' % t, font=font('sb', 14), fill=WARM)
        p = os.path.join(outdir, '%s_check_%02d.jpg' % (stem, k0 // (cols * rows_) + 1))
        im.save(p, quality=86)
        sp.append(p)
    return fails, sp


# ------------------------------------------------------------------ render
def iter_out(P, upright):
    rd = FrameReader(upright)
    seg_i, src_i, out_i = 0, 0, 0
    segs = P.tl.segs
    try:
        while seg_i < len(segs):
            fr = rd.read()
            if fr is None:
                break
            fa, fb = segs[seg_i]
            if src_i >= fa:
                yield out_i, src_i, fr
                out_i += 1
                if src_i + 1 >= fb:
                    seg_i += 1
            src_i += 1
    finally:
        rd.close()


def hb_visibility(hb, m):
    """m = person mask (rows from y=0), float 0..1. Returns (pixel share readable, [visible share per letter])."""
    num = den = 0.0
    letters = []
    for (spr, inf), (x, y) in zip(hb['sprites'], hb['pos']):
        mk = inf['mask']
        h, w = mk.shape
        x0, y0 = int(round(x)), int(round(y))
        sx0, sy0 = max(0, -x0), max(0, -y0)
        X0, Y0, X1, Y1 = x0 + sx0, y0 + sy0, min(W, x0 + w), min(m.shape[0], y0 + h)
        if X1 <= X0 or Y1 <= Y0:
            continue
        a = (mk[sy0:sy0 + Y1 - Y0, sx0:sx0 + X1 - X0] > 0.5).astype(np.float32)
        vis = a * (1 - m[Y0:Y1, X0:X1])
        num += float(vis.sum())
        den += float(a.sum())
        for lx0, lx1 in inf['letters']:
            c0, c1 = max(0, int(lx0) - sx0), max(0, int(math.ceil(lx1)) - sx0)
            la = float(a[:, c0:c1].sum())
            if la > 0:
                letters.append(float(vis[:, c0:c1].sum()) / la)
    return num / max(1.0, den), letters


def hook_prepass(P, upright):
    """segment the hook frames once, then place the title behind his head: as low as possible while every
    letter keeps >= 55 % of its pixels (>= 80 % of all text pixels readable); fallback >= 80 % of the letters
    readable; otherwise the normal hook box."""
    seg = Segmenter()
    if not seg.ok:
        return None, 'no segmenter (%s)' % seg.err
    lut, vig = P.grade
    fpsf = float(P.fps)
    masks = []
    prev_src, prev_z = None, None
    for out_i, src_i, fr in iter_out(P, upright):
        t = out_i / fpsf
        if t > P.hook_t1:
            break
        z = zone_at(P, t)
        if prev_src is not None and (src_i != prev_src + 1 or z is not prev_z):
            seg.reset()
        prev_src, prev_z = src_i, z
        Mb, _ = xforms(P, t)
        img = grade(warp(fr, Mb), lut, vig)
        m = seg(img)
        if t >= P.hook_t0 and out_i % 2 == 0:
            masks.append((cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[:1100] * 255).astype(np.uint8))
    seg.close()
    if not masks:
        return None, 'no frames'
    hb = P.hb
    fmasks = [mm.astype(np.float32) / 255.0 for mm in masks]
    res = []
    tops = list(range(int(TOPMIN), int(max(TOPMIN, hb['want_head'] - 0.15 * hb['block_h'])) + 1, 6))
    for top in sorted(tops, reverse=True):                        # lowest (most "behind") first
        place_hook_behind(hb, top)
        pix, lread, worst = [], [], []
        for m in fmasks:
            pv, lv = hb_visibility(hb, m)
            pix.append(pv)
            lread.append(sum(1 for v in lv if v >= 0.6) / float(max(1, len(lv))))
            worst.append(min(lv) if lv else 1.0)
        res.append((top, min(pix), min(lread), min(worst), float(np.mean(pix))))
    pick = next((r for r in res if r[3] >= 0.55 and r[1] >= 0.80), None)
    if pick is None:
        pick = next((r for r in res if r[2] >= 0.80 and r[1] >= 0.60), None)
    if pick is None:
        r = max(res, key=lambda r: r[2])
        return None, 'only %d%% of the letters readable at the highest position' % round(r[2] * 100)
    place_hook_behind(hb, pick[0])
    return (pick[0], pick[1], pick[4], pick[2], pick[3]), ''


def render(P, upright, out_video, stats):
    lut, vig = P.grade
    fpsf = float(P.fps)
    pvw = getattr(P, 'preview', None)
    if pvw is not None:                                                   # v8g: 540p preview of the asked seconds
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s',
                                '%dx%d' % (W, H), '-r', str(P.fps), '-i', '-', '-vf', 'scale=540:960:flags=area',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                                out_video], stdin=subprocess.PIPE)
        os.makedirs(P.preview_dir, exist_ok=True)
    else:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s',
                                '%dx%d' % (W, H), '-r', str(P.fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium',
                                '-b:v', '11M', '-maxrate', '12M', '-bufsize', '24M',          # v8d: ~11 Mbps
                                '-profile:v', 'high', '-pix_fmt', 'yuv420p', out_video], stdin=subprocess.PIPE)

    def _pv_save(img_, t_):
        if pvw is not None and int(round(t_ * fpsf)) % 6 == 0:
            cv2.imwrite(os.path.join(P.preview_dir, 't%06.2f.jpg' % t_), cv2.resize(img_, (540, 960),
                        interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
    bl = Blitter()
    P.blitter = bl
    need_seg = P.opt.bg_pop or P.hb is not None or any(g.get('photo') for g in P.visuals) or getattr(P, 'gfx_on', False)
    seg = Segmenter() if need_seg else None
    if seg is not None and not seg.ok:
        log('    (segmentation unavailable: %s - background pop / text-behind / photo layout off)' % seg.err)
        seg = None
    P.seg_kind = seg.kind if seg else 'none'
    prev_src, prev_z, prev_photo = None, None, None
    last = None
    hb = P.hb
    if hb is not None:
        grad = np.zeros((int(hb['top'] + hb['block_h'] + 120), 1, 1), np.float32)
        gy = np.arange(grad.shape[0], dtype=np.float32)
        grad[:, 0, 0] = 0.42 * np.clip(1 - gy / grad.shape[0], 0, 1) ** 1.2
    hook_flick = []
    blank = None
    bseg, prev_br = None, None
    if P.broll:                                                           # v6: Umesh bubble over the B-roll
        bseg = Segmenter()
        if not bseg.ok:
            log('    (segmentation unavailable: %s - bubble shows the plain crop)' % bseg.err)
            bseg = None
        load_broll_frames(P)
    for out_i, src_i, fr in iter_out(P, upright):
        t = out_i / fpsf
        if pvw is not None and not any(a - 2.0 / fpsf <= t < b for a, b in pvw):
            stats['frames'] += 1                                         # v8g preview: not asked - skipped
            if seg is not None:
                seg.reset()
            prev_src = None
            continue
        br = broll_at(P, t)
        if br is not None:
            if br is not prev_br and bseg is not None:
                bseg.reset()
            mb = mask_full(bseg(fr)) if bseg is not None else np.ones((H, W), np.float32)
            img = footage_frame(P, br, t)
            img = apply_transition(P, img, out_i, stats)                 # v7
            r = draw_bubble(P, img, t, br, fr, mb)
            stats['bub_rects'].append((t, r, P.broll.index(br)))
            if any(g['t0'] <= t < g['t1'] for g in P.visuals) or any(b['t0'] <= t < b['t1'] for b in P.bigwords):
                stats['icon_in_broll'].append(round(t, 2))
            draw_caption(P, img, t, bl, stats)
            img = apply_shake(P, img, out_i, stats)
            img = add_grain(P, img, out_i)
            draw_progress(P, img, t)
            enc.stdin.write(img.tobytes())
            last = img
            stats['frames'] += 1
            stats['broll_frames'] += 1
            prev_br = br
            if seg is not None:
                seg.reset()
            prev_src = None
            continue
        prev_br = None
        if P.only is not None and not any(abs(t - x) < 0.6 / fpsf for x in P.only):
            if blank is None:
                blank = np.zeros((H, W, 3), np.uint8)
            enc.stdin.write(blank.tobytes())                              # v8d preview: only the frames asked for
            stats['frames'] += 1
            continue
        z = zone_at(P, t)
        Mb, Mp = xforms(P, t)
        img = grade(warp(fr, Mb), lut, vig)
        pass                                                             # v8h: kinetic hook zoom WITHOUT motion blur
        photo = photo_at(P, t)
        hb_on = hb is not None and P.hook_t0 <= t < P.hook_t1
        m = None
        if seg is not None and (P.opt.bg_pop or hb_on or Mp is not None or getattr(P, 'gfx_on', False)):
            if prev_src is not None and (src_i != prev_src + 1 or z is not prev_z or photo is not prev_photo):
                seg.reset()
            n0 = len(seg.flick)
            ms = seg(img)
            if hb_on and len(seg.flick) > n0:
                hook_flick.append(seg.flick[-1])
            m = mask_full(ms)[..., None]
        prev_src, prev_z, prev_photo = src_i, z, photo
        if m is not None:
            if Mp is not None:
                bg = cv2.GaussianBlur(img, (0, 0), 18).astype(np.float32) * 0.62
                pers = cv2.warpAffine(img, Mp, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                mp_ = cv2.warpAffine(m[..., 0], Mp, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)[..., None]
                img = (pers.astype(np.float32) * mp_ + bg * (1 - mp_)).clip(0, 255).astype(np.uint8)
            else:
                if P.opt.bg_pop and P.ctype != 'WALKTHROUGH':
                    bg = cv2.GaussianBlur(img, (0, 0), 5).astype(np.float32) * 0.85
                else:
                    bg = img.astype(np.float32)
                if hb_on:
                    gh = grad.shape[0]
                    k = (t - P.hook_t0) * fpsf
                    a_in = clamp((P.hook_t1 - t) * fpsf / 5.0, 0, 1)            # full from frame 0
                    bg[:gh] = bg[:gh] * (1 - grad * a_in) + np.array(NAVY[::-1], np.float32) * grad * a_in
                    tmp = np.clip(bg, 0, 255).astype(np.uint8)
                    if getattr(P, 'kh_on', False):
                        draw_hook_words(P, tmp, out_i, bl, a_in)              # v7 words pop in one by one
                    else:
                        for (spr, inf), (x, y) in zip(hb['sprites'], hb['pos']):
                            bl.blit(tmp, spr, x, y, a_in, 'hook')
                    if out_i == 0:
                        stats['cover'] = a_in
                    if a_in > 0.99 and (not getattr(P, 'kh_on', False) or out_i >= hb['landed_f']):
                        pv, lv = hb_visibility(hb, m[..., 0])
                        stats['hb_vis'].append(pv)
                        stats['hb_letters'].append(sum(1 for v in lv if v >= 0.6) / float(max(1, len(lv))))
                        stats['hb_worst'].append(min(lv) if lv else 1.0)
                    bg = tmp.astype(np.float32)
                img = (img.astype(np.float32) * m + bg * (1 - m)).clip(0, 255).astype(np.uint8)
        elif hb_on:
            pass
        if P.hook_on and P.hb is None and P.hookbox and P.hook_t0 <= t < P.hook_t1:
            k = (t - P.hook_t0) * fpsf
            a = clamp((P.hook_t1 - t) * fpsf / 4.0, 0, 1)
            if out_i == 0:
                stats['cover'] = a
            bl.blit(img, P.hookbox['sprite'], P.hookbox['rect'][0], P.hookbox['rect'][1], a, 'hook')
        P.clean_last = img.copy()
        img = v9b_sticker(P, img, t, m, stats)                            # v9b: sticker pop (outline + pop)
        P.cur_mask = m if getattr(P, 'gfx_on', False) else None          # v8f: header behind his head
        if getattr(P, 'gfx_on', False):                                 # v8b: split frame under a photo card
            img = gfx_frame(P, img, t)
        img = apply_transition(P, img, out_i, stats)                     # v7 (picture only, not the text)
        if getattr(P, 'gfx_on', False):                                 # v8: plan, header, photo card
            gfx_draw(P, img, t, out_i, bl, stats)
        draw_visuals(P, img, t, bl, stats)
        big = draw_bigword(P, img, t, bl)
        if not big:
            gfx_caption(P, img, t, bl, stats)
        img = apply_shake(P, img, out_i, stats)
        img = add_grain(P, img, out_i)
        draw_progress(P, img, t)
        enc.stdin.write(img.tobytes())
        _pv_save(img, t)
        last = img
        stats['frames'] += 1
    P.card_t0_real = stats['frames'] / fpsf
    # end card
    fes = [face_out(P, max(0.0, P.speech_end - 0.02 - q / fpsf), raw=True) for q in range(int(0.4 * fpsf))]
    fes = [f for f in fes if f]
    P.end_face = tuple(float(v) for v in np.median(np.array(fes), axis=0)) if fes else None   # v8g: robust
    P.end_face_bottom = P.end_face[3] if fes else None                    # the end card goes below his chin
    clean_last = getattr(P, 'clean_last', None)
    clean_last = last if clean_last is None else clean_last      # v8c: the real frame, no captions / graphics
    bg, layers, rects = make_end_card(P, clean_last, P.headshot)
    nend = int(round(END_DUR * fpsf))
    P.card_layers = (bg, layers, rects)
    for k in range(nend):
        u = k / fpsf
        if pvw is not None and not any(a <= P.card_t0_real + u < b for a, b in pvw):
            continue
        frc = end_card_frame(P, u, clean_last, bg, layers, bl, animate=P.opt.end_anim)
        enc.stdin.write(frc.tobytes())
        _pv_save(frc, P.card_t0_real + u)
        if k == nend - 1:
            P.end_frame = frc
    enc.stdin.close()
    enc.wait()
    P.card_rects = rects
    P.total = (stats['frames'] + nend) / fpsf
    stats['flicker'] = seg.flick if seg else []
    if bseg is not None:
        stats['bub_flicker'] = bseg.flick
        bseg.close()
    for b in P.broll:
        b.pop('frames', None)
    if seg is not None:
        seg.close()
    stats['hook_flicker'] = hook_flick


# ------------------------------------------------------------------ audio: voice + self-made SFX
SR = 48000


def read_wav_f32(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    pcm = (x * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def sfx_whoosh(dur=0.25, seed=7, lo=350.0, hi=3200.0):
    """filtered noise sweep (state-variable band-pass, lo -> hi Hz) with a soft swell and L->R pan."""
    rng = np.random.default_rng(seed)
    n = int(SR * dur)
    x = rng.standard_normal(n).astype(np.float64)
    u = np.arange(n) / float(n)
    fc = lo * (hi / lo) ** u
    f = 2 * np.sin(np.pi * fc / SR)
    q = 1 / 1.4
    low = band = 0.0
    y = np.empty(n)
    for i in range(n):
        high = x[i] - low - q * band
        band += f[i] * high
        low += f[i] * band
        y[i] = band
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.6 * (0.6 + 0.4 * u)
    y *= env
    y /= (np.abs(y).max() + 1e-9)
    pan = 0.25 + 0.5 * u
    return np.stack([y * np.cos(pan * np.pi / 2), y * np.sin(pan * np.pi / 2)], 1) * 1.2


def sfx_pop(dur=0.09):
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    fr = 380 + 620 * np.exp(-t / 0.018)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    env = np.exp(-t / 0.024) * np.clip(t / 0.003, 0, 1)
    y = np.sin(ph) * env
    rng = np.random.default_rng(3)
    click = rng.standard_normal(n) * np.exp(-t / 0.002) * 0.25
    y = y + np.diff(np.concatenate([[0], click]))
    y /= (np.abs(y).max() + 1e-9)
    return np.stack([y, y], 1)


def sfx_hit(dur=0.42):
    """v7 soft low 'hit': sub thump 78 -> 38 Hz + low-passed noise transient."""
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    fr = 38 + 40 * np.exp(-t / 0.05)
    y = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.clip(t / 0.004, 0, 1) * np.exp(-t / 0.13)
    rng = np.random.default_rng(11)
    nz = rng.standard_normal(n) * np.exp(-t / 0.018)
    lp, acc = np.empty(n), 0.0
    for i in range(n):
        acc += 0.07 * (nz[i] - acc)
        lp[i] = acc
    y = y + 0.5 * lp / (np.abs(lp).max() + 1e-9)
    y /= (np.abs(y).max() + 1e-9)
    return np.stack([y, y], 1)


def _st(y):
    y = y / (np.abs(y).max() + 1e-9)
    return np.stack([y, y], 1)


def sfx_click(dur=0.06):
    """v8i: soft mouse click - two short filtered transients (press + release)."""
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    rng = np.random.default_rng(5)
    y = np.zeros(n)
    for t0, a in ((0.0, 1.0), (0.032, 0.55)):
        k = (t - t0)
        m = k >= 0
        y[m] += a * (np.sin(2 * np.pi * 2600 * k[m]) * 0.6 + rng.standard_normal(m.sum()) * 0.4) * np.exp(-k[m] / 0.0035)
    return _st(y)


def sfx_phone(dur=0.32):
    """v8i: short phone tap / ring - two quick dual-tone blips (1.2 + 1.6 kHz)."""
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    y = np.zeros(n)
    for t0 in (0.0, 0.14):
        k = t - t0
        m = (k >= 0) & (k < 0.11)
        env = np.clip(k[m] / 0.004, 0, 1) * np.exp(-k[m] / 0.05)
        y[m] += (np.sin(2 * np.pi * 1209 * k[m]) + np.sin(2 * np.pi * 1633 * k[m])) * env
    return _st(y)


def sfx_ding(dur=0.45):
    """v8i: soft ding for a tip badge - bell partials with a quick attack and a short ring."""
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in
            ((1318.5, 1.0, 0.16), (2637.0, 0.35, 0.08), (3950.0, 0.12, 0.05)))
    return _st(y * np.clip(t / 0.003, 0, 1))


def sfx_ching(dur=0.55):
    """v8i: light cash-register 'ching' - inharmonic metallic partials + a tiny bright noise burst."""
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in
            ((2093.0, 1.0, 0.20), (3322.0, 0.6, 0.14), (4699.0, 0.4, 0.10), (6272.0, 0.2, 0.06)))
    rng = np.random.default_rng(9)
    y = y + rng.standard_normal(n) * np.exp(-t / 0.006) * 0.5
    return _st(y * np.clip(t / 0.002, 0, 1))


def sfx_riser(dur=0.8):
    """v8i: soft riser for the hook - a rising filtered-noise sweep with a gentle tone glide, fading in."""
    w = sfx_whoosh(dur=dur, seed=21, lo=200.0, hi=2600.0)[:, 0]
    n = len(w)
    t = np.arange(n) / float(SR)
    tone = np.sin(2 * np.pi * np.cumsum(220 + 440 * (t / t[-1]) ** 2) / SR) * 0.25
    y = (w + tone) * (t / t[-1]) ** 1.5
    return _st(y)


SFX_WORDS = (                                     # v8i: (word stems / phrase, sound, priority) - from his words
    (('click',), 'click', 1),
    (('call',), 'phone', 1),
    (('price', 'pricing', 'priced', 'overpriced', 'offers', 'offer'), 'ching', 2),
)
SFX_MIN_GAP, SFX_MAX = 1.0, 10


def plan_sfx(P):
    """v8i sound design: short self-made sounds on his words and on the graphics, ~5-10 per reel, never two within
    1 s, each on the beat of its word / graphic. Returns [(t, kind, why, priority)]."""
    fpsf = float(P.fps)
    cand = []
    if getattr(P, 'hb', None) or getattr(P, 'title', None) or getattr(P, 'hookbox', None):
        cand.append((0.0, 'riser', 'hook', 0))
    for h in P.gfx_heads:
        if h.get('tip') and h.get('part', 1) == 1:
            cand.append((h['t0'] + (0 if h['instant'] else 2 / fpsf), 'ding', 'tip %d badge "%s"'
                         % (h['tip'][0], h['headline']), 0))
    for b in P.bigwords:
        cand.append((b['t0'] + 0.02, 'pop', 'big word "%s"' % b['text'], 0))
    for g in P.visuals:                                     # spoken icon chips pop in
        cand.append((g['t0'] + 0.02, 'pop', 'icon "%s"' % ' + '.join(c['label'] for c in g['chips']), 1))
    for c in P.gfx_cards:
        if c['kind'] == 'plan':
            cand.append((c['t0'] - 0.10, 'whoosh', 'floor plan in', 1))
        elif c.get('shows'):
            cand.append((c['shows'][0]['t0'] - 0.05, 'whoosh', 'card in "%s"' % os.path.basename(c['image']), 1))
    for w in P.words:
        cw = core(w['w'])
        for keys, kind, pr in SFX_WORDS:
            if any(cw == k or (k != 'call' and cw.startswith(k)) for k in keys):
                cand.append((w['so'] + 0.02, kind, 'word "%s"' % w['w'].strip(',.?!'), pr))
                break
    cand += v9_sfx(P)                                       # v9: every explainer type its own sound
    cand.sort(key=lambda x: (x[3], x[0]))
    out = []
    for c in cand:
        if c[0] < 0 or c[0] > P.speech_end:
            continue
        if any(abs(c[0] - o[0]) < SFX_MIN_GAP for o in out):
            continue
        if len(out) >= SFX_MAX:
            break
        out.append(c)
    return sorted(out)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def build_audio(P, wav48, out_wav, work, stats):
    fpsf = float(P.fps)
    lines = []
    for k, (fa, fb) in enumerate(P.tl.segs):
        a, b = fa / fpsf, fb / fpsf
        d = b - a
        lines.append('[0:a]atrim=start=%.6f:end=%.6f,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=%.3f,'
                     'afade=t=out:st=%.6f:d=%.3f[a%d];' % (a, b, AFADE, max(0, d - AFADE), AFADE, k))
    lines.append(''.join('[a%d]' % k for k in range(len(P.tl.segs))) +
                 'concat=n=%d:v=0:a=1[cat]' % len(P.tl.segs))
    fcs = os.path.join(work, 'audio_cut.txt')
    open(fcs, 'w').write('\n'.join(lines))
    cut = os.path.join(work, 'cut.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', wav48, '-filter_complex_script', fcs, '-map', '[cat]',
         '-c:a', 'pcm_s16le', '-ar', str(SR), '-ac', '2', cut])
    if getattr(P, 'denoise', None):                        # v8i: gate the voice alone, then add the sounds
        cutg = os.path.join(work, 'cut_gated.wav')
        run(['ffmpeg', '-v', 'error', '-y', '-i', cut, '-af', VOICE_GATE, '-c:a', 'pcm_s16le', '-ar', str(SR),
             '-ac', '2', cutg])
        cut = cutg
    voice = read_wav_f32(cut)
    n_total = int(round(P.total * SR))
    mix = np.zeros((n_total, 2), np.float32)
    mix[:min(len(voice), n_total)] = voice[:n_total]
    # voice level while he speaks (50 ms windows)
    win = int(0.05 * SR)
    vm = voice.mean(1)
    nw = len(vm) // win
    vw = 20 * np.log10(np.sqrt(np.mean(vm[:nw * win].reshape(nw, win) ** 2, 1)) + 1e-9) if nw else np.array([-90.0])
    speech_db = float(np.percentile(vw[vw > vw.max() - 30], 60)) if nw else -30.0
    voice_peak = 20 * np.log10(np.abs(voice).max() + 1e-9)
    in_word = np.zeros(n_total, bool)
    for w in P.words:
        in_word[int(w['so'] * SR):int(w['eo'] * SR)] = True
    events = []
    if P.opt.sfx:                                           # v8i: word-triggered sound design
        bank = dict(click=sfx_click(), phone=sfx_phone(), ding=sfx_ding(), ching=sfx_ching(), pop=sfx_pop(),
                    whoosh=sfx_whoosh(dur=0.30, seed=11, lo=180.0, hi=1800.0), riser=sfx_riser(),
                    hit=sfx_hit())                                           # v9: the 'dont' stamp
        P.sfx_plan = plan_sfx(P)
        for t, kind, why, pr in P.sfx_plan:
            events.append((kind, t, bank[kind], why))
    sfx = np.zeros((n_total, 2), np.float32)
    rep = []
    for kind, t0, snd, what in events:
        i0 = max(0, int(t0 * SR))
        seg = snd[:max(0, min(len(snd), n_total - i0))]
        if not len(seg):
            continue
        act = seg[np.abs(seg).mean(1) > 0.1 * np.abs(seg).max()]
        gain = 10 ** (((speech_db - SFX_UNDER) - rms_db(act)) / 20.0)
        # ducked under words: inside a word the effect drops a further 8 dB (smooth 15 ms ramps)
        iw = in_word[i0:i0 + len(seg)].astype(np.float32)
        k_ = max(1, int(0.015 * SR))
        iw = np.convolve(iw, np.ones(k_, np.float32) / k_, mode='same')
        env = (10 ** (-8.0 * iw / 20.0)).astype(np.float32)[:, None]
        seg = seg * env
        # never cover a word: >= 15 dB under his speech level (or the word itself if louder) in every 20 ms window
        w2 = int(0.02 * SR)
        worst = -99.0
        for _ in range(6):
            worst = -99.0
            for j in range(0, len(seg) - w2, w2):
                a, b = i0 + j, i0 + j + w2
                if not in_word[a:b].any():
                    continue
                ref = max(rms_db(voice[a:b]) if b <= len(voice) else -90.0, speech_db - 6.0)
                worst = max(worst, rms_db(seg[j:j + w2] * gain) - ref)
            if worst <= -15.0:
                break
            gain *= 10 ** ((-15.0 - worst - 0.5) / 20.0)
        sfx[i0:i0 + len(seg)] += seg * gain
        rep.append((kind, t0, what, 20 * np.log10(np.abs(seg * gain).max() + 1e-9), worst))
    mix += sfx
    raw = os.path.join(work, 'mix_raw.wav')
    write_wav(raw, mix)
    _, err = run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                  '-f', 'null', '-'])
    m = json.loads(err[err.rfind('{'):err.rfind('}') + 1])
    ln = ('loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:'
          'offset=%s:linear=true' % (m['input_i'], m['input_tp'], m['input_lra'], m['input_thresh'],
                                     m['target_offset']))
    gate = ''                                                   # v8i: the voice was gated before the mix
    run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', ln + gate + ',aresample=48000,apad=whole_dur=%.4f' % P.total,
         '-t', '%.4f' % P.total, '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', out_wav])
    _, err = run(['ffmpeg', '-hide_banner', '-i', out_wav, '-af', 'ebur128', '-f', 'null', '-'])
    mm = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    lufs = float(mm[-1]) if mm else None
    stats['sfx'] = rep
    stats['voice_peak'] = voice_peak
    stats['speech_db'] = speech_db
    stats['sfx_peak'] = 20 * np.log10(np.abs(sfx).max() + 1e-9) if events else None
    return lufs


def mux(video, wav, out, total):
    run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', '%.4f' % total,
         os.path.abspath(out)])


# ------------------------------------------------------------------ post-render check
def post_render_check(P, final):
    det = FaceDet((540, 960))
    problems = []
    for i, c in enumerate(P.caps):
        if any(b['t0'] <= (c['t0'] + c['t1']) / 2 < b['t1'] for b in P.bigwords):
            continue
        for t in (c['t0'] + 0.15, (c['t0'] + c['t1']) / 2):
            if getattr(P, 'gfx_on', False) and (gfx_cap_mode(P, t) is not None or plan_at(P, t) is not None):
                continue                                                    # v8b: in the navy strip / plan
            fr = grab(final, t, (540, 960))
            if fr is None:
                continue
            f = det.detect(fr)
            if f and rect_hit(c['box_rect'], (f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h'])):
                problems.append(('caption', i, f['y'] + f['h']))
                break
    for gi, g in enumerate(P.visuals):
        tm = (g['t0'] + g['t1']) / 2
        fr = grab(final, tm, (540, 960))
        if fr is not None:
            f = det.detect(fr)
            if f and rect_hit(vis_rect(g, tm), (f['x'], f['y'] - 0.35 * f['h'], f['x'] + f['w'], f['y'] + f['h']), 8):
                problems.append(('visual', gi, f['y']))
    return problems


# ------------------------------------------------------------------ v7 self-check
def v7_checks(P, final, stats, line, log):
    fpsf = float(P.fps)
    log('    --- v7 NEXT LEVEL ---')
    if getattr(P, 'kh_on', False):
        log('    [INFO] kinetic hook: 115%% -> 100%% in %d frames, no motion blur (v8h)' % KH_F)
        if P.hb:
            ws = P.hb['words']
            line(all(b['start'] - a['start'] == KH_STEP for a, b in zip(ws[1:-1], ws[2:])),
                 'kinetic hook: %d words pop in 60->105->100%% (%s), 3 frames apart, behind his head; '
                 'whole title in by frame %d (%.2fs) - cover image written' % (
                     len(ws), ' '.join(w['text'] for w in ws), P.hb['landed_f'], P.hb['landed_f'] / fpsf))
    if P.opt.transitions:
        trs = P.transitions
        types = [tr['type'] for tr in trs]
        same = [i for i in range(1, len(types)) if types[i] == types[i - 1]]
        log('    [INFO] transitions: clean cuts%s (v8h: no zoom / whip blur, no light-leak flash)'
            % ((', %d soft 4-frame crossfades at B-roll in / out' % len(trs)) if trs else ''))
        need = [x for b in P.broll for x in (b['t0'], b['t1'])]
        miss = [x for x in need if not any(abs(x - tr['t']) < 1e-3 for tr in trs)]
        line(not miss, 'transitions on every B-roll in/out (%d of %d)' % (len(need) - len(miss), len(need)))
        cta0 = min(cta_start(P), P.speech_end)
        bad = [tr['t'] for tr in trs if tr['t'] < P.hook_t1 or tr['t'] + tr['D'] / 2.0 / fpsf > cta0 + 0.12]
        line(not bad, 'no transition in the hook, the call to action (from %.2fs) or the end card%s'
             % (cta0, (': %s' % bad) if bad else ''))
        nwh = len([r for r in stats.get('sfx', []) if r[2].startswith('transition')])
        if P.opt.sfx:
            line(nwh == len(trs), 'each transition has a whoosh (%d/%d)' % (nwh, len(trs)))
        else:
            log('    [INFO] transitions are silent: voice only (sound effects off, --sfx turns them on)')
    if P.opt.impact and P.impacts:
        mx = max([v for _, v in stats.get('shake', [])], default=0)
        hits = [r for r in stats.get('sfx', []) if r[0] == 'hit']
        line(mx <= SHAKE_PX + 1e-6 and len(hits) == len(P.impacts),
             'impact: %d (%s) - shake max %.1f px (<= 6), decays over %d frames, soft low hit under the voice'
             % (len(P.impacts), '; '.join('%.2fs %s' % (im['t'], im['why']) for im in P.impacts), mx, SHAKE_F))
    if P.opt.kinetic_captions:
        log('    [INFO] kinetic captions: %d phrases, every word pops 90->108->100%%, active word Orange 108%%'
            % len(P.caps))
    if P.opt.cinematic:
        log('    [INFO] cinematic look: S-curve, warm mids, cool shadows, highlight roll-off, grain %.1f%%, vignette 15%%'
            % (100 * GRAIN))
        if P.broll and getattr(P, 'talk_lab', None) is not None:
            ref = P.talk_lab[0]
            dE = lambda m: float(np.linalg.norm((m - ref) * np.array([100 / 255.0, 1, 1])))
            for b in P.broll:
                if b.get('lab_before') is not None:
                    line(dE(b['lab_after']) <= dE(b['lab_before']) + 1e-6,
                         'B-roll "%s" colour-matched to the talking shots: Lab distance %.1f -> %.1f'
                         % (b['word'], dE(b['lab_before']), dE(b['lab_after'])))
    if P.broll and P.opt.whole_room:
        for b in P.broll:
            sw = b.get('src_w') or 1
            cov = (b['x_range'][1] - b['x_range'][0]) / float(sw)
            kind = b['shot'].get('kind', 'wide')
            line(cov >= 0.98 if kind == 'wide' else True,
                 'B-roll "%s" #%02d %s (%s): %s - %d%% of the frame width shown'
                 % (b['word'], b['shot']['id'], b['label'], kind,
                    ('pan ' + ('left->right' if b['shot'].get('pan_dir', 1) > 0 else 'right->left')
                     + ' (follows the camera)') if kind == 'wide' else 'slow zoom-in', round(100 * cov)))
            pool = [s for s in P.shots if s['use'] and s['label'] in b['allowed'] and 'score10' in s]
            best = max(s['score10'] for s in pool) if pool else 0
            log('    [INFO] B-roll "%s": shot #%02d score %.1f (best of %d %s shots: %.1f)' % (
                b['word'], b['shot']['id'], b['shot'].get('score10', 0), len(pool), '/'.join(b['allowed']), best))
    if P.broll and P.opt.bubble_pop:
        gaps = [b['cap_top'] - (b['bub'][1] + (BUB_D / 2.0 + BUB_RING) * 1.10) for b in P.broll]
        sc = [x[1] for x in getattr(P, 'bub_scales', [])]
        line(min(gaps) >= BUB_GAP_CAP - 0.5 and sc and max(sc) <= 1.101 and max(sc) >= 1.09,
             'bubble: bottom-left, %d px above the captions even at 110%% (>= 60), shadow visible, pops 0->110->100%% '
             'in 8 frames (first frame %.0f%%, peak %.0f%%)' % (min(gaps), 100 * sc[0] if sc else 0,
                                                                100 * max(sc) if sc else 0))
    if P.opt.pace:
        gaps, end = pace_gaps(P, final=True)
        mg = max([g[0] for g in gaps], default=0)
        n_ev = len([1 for t, _ in pace_events(P, True) if t <= end])
        bad = [g for g in gaps if g[0] > PACE_MAX + 0.05]
        blk = getattr(P, 'pace_blocked', [])
        own = [g for g in bad if not any(a <= g[1] + 0.3 and g[2] - 0.3 <= b for a, b in blk)]
        line(not own, 'pace: %d changes before %.2fs, longest stretch without a change %.2fs (<= 2.5 s)%s'
             % (n_ev, end, mg,
                (' at %.2f-%.2fs' % own[0][1:]) if own else ''))
        for g in bad:
            if g not in own:
                log('    [INFO] pace: %.2f-%.2fs (%.1f s) has no change - no punch-in allowed there (his face at the '
                    'frame edge, or a card / floor plan / spoken icon needs the wide shot)' % (g[1], g[2], g[0]))


# ------------------------------------------------------------------ check frames
def export_checks(P, final, outdir, stem, stats):
    os.makedirs(outdir, exist_ok=True)
    fpsf = float(P.fps)
    paths = []

    def shot(name, t):
        p = os.path.join(outdir, '%s_%s.jpg' % (stem, name))
        run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % max(0.0, t), '-i', final, '-frames:v', '1', '-q:v', '2', p])
        paths.append((name, t, p))
        return p

    shot('t00.0_cover', 0.0)
    shot('t03.0', 3.0)
    shot('t03.2_glide', 3.0 + 4.0 / fpsf)                                 # mid-glide at the end of the hook
    shot('t06.0', 6.0)
    for k, g in enumerate(P.visuals):
        lab = re.sub(r'[^A-Z0-9]+', '_', g['chips'][0]['label'].upper()).strip('_')
        t = min(g['t1'] - 0.05, g['t0'] + (DRAW_F + 0.5) / fpsf)          # icon + label landed
        shot('visual%d_%s_landed' % (k + 1, lab), t)
    for k, b in enumerate(getattr(P, 'broll', [])):                       # v6: B-roll with the bubble
        wd = re.sub(r'[^a-z0-9]+', '_', b['word'].lower()).strip('_')
        shot('broll%d_%s_%s' % (k + 1, b['label'], wd), b['t0'] + min(1.0, (b['t1'] - b['t0']) / 2))
    key = [dict(t0=f[0], t1=f[1]) for f in getattr(P, 'broll_forb', []) if f[2] == 'key line'] or \
        [z for z in P.zones if z['level'] == 'KEY']
    if key:
        shot('fullscreen_key_line', (key[0]['t0'] + key[0]['t1']) / 2)
    shot('end_card_complete', P.total - 0.3)
    fk = lambda k: max(0.0, k / fpsf - 0.002)                              # exact frame k
    shot('v7_1_hook_0.00s_cover', 0.0)                                     # v7 check frames
    shot('v7_2_hook_mid_animation', fk(5))
    trs = getattr(P, 'transitions', [])
    tr = next((x for x in trs if x['type'] == 'whip'), trs[0] if trs else None)
    if tr:
        shot('v7_3_transition_%s_mid' % tr['type'], fk(tr['f'] - 1))
    if P.broll:
        b = P.broll[0]
        k0, k1 = int(math.ceil(b['t0'] * fpsf - 1e-6)), int(math.ceil(b['t1'] * fpsf - 1e-6))
        shot('v7_4_broll_pan_start', fk(k0 + 4))
        shot('v7_5_broll_pan_end', fk(k1 - 4))
        shot('v7_6_bubble', fk((k0 + k1) // 2))
    if getattr(P, 'impacts', []):
        shot('v7_7_impact', fk(P.impacts[0]['f'] + 1))
    shot('v7_8_end_card', P.total - 0.3)
    if getattr(P, 'kh_on', False) and P.hb:                                # clean cover image with the full title
        cov = os.path.join(outdir, '%s_cover.jpg' % stem)
        run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.4f' % fk(max(KH_F, P.hb['landed_f']) + 2), '-i', final,
             '-frames:v', '1', '-q:v', '2', cov])
        paths.append(('cover', 0, cov))
    return paths, None


# ------------------------------------------------------------------ main
class Opt:
    pass


def load_photos(path):
    if not path:
        return {}
    data = json.load(open(path))
    if isinstance(data, dict):
        data = [dict(file=v, label=k) for k, v in data.items()]
    base = os.path.dirname(os.path.abspath(path))
    out = {}
    for d in data:
        f = d['file'] if os.path.isabs(d['file']) else os.path.join(base, d['file'])
        lab = d['label'].lower().strip()
        icon = PHOTO_ICON.get(lab) or PHOTO_ICON.get(stem(lab))
        if icon is None:
            for ph_list, ic, _, _ in VISUAL_MAP:
                if lab in ph_list or stem(lab) in [stem(p) for p in ph_list]:
                    icon = ic
                    break
        if icon and os.path.exists(f) and icon not in out:
            out[icon] = dict(file=f, label=d['label'])
    return out


# ====================================================================================================================
# v9 EXPLAINER DIRECTOR - the graphics EXPLAIN what he says (sound off), drawn in code, laid out per frame
# ====================================================================================================================
EXP_TYPES = ('flow', 'compare', 'checklist', 'dont', 'stack', 'trend')
SB_CARD_TYPES = ('photo', 'plan', 'header', 'tip', 'hook', 'end')       # storyboard visuals made by the v8 parts
EXP_EM_MIN, EXP_EM_MAX, EXP_EM_SELFIE = 48, 84, 64     # text size (px em at 1080 wide): never below 48
EXP_D_MIN, EXP_D_MAX, EXP_HOLD = 2.0, 4.5, 1.9
EXP_D_PREF = 2.6                                       # a single-part explainer stays ~2.6 s         # on screen 2.0-4.5 s, held ~1.7 s after the last part
EXP_PART_LAG = 0.30                                    # every part on its word (within 0.3 s)
EXP_PANEL_R = 20                                       # rounded 20 px panels
EXP_POP_F, EXP_OUT_F = 7, 6                            # pop in (0.6 -> 106 -> 100 %), fade out
EXP_FOLLOW_MAX = 70                                    # px the explainer may follow him
EXP_GRID = 6                                           # layout grid cell (px)
EXP_GAP_HEAD, EXP_GAP_CAP = 28, 16                     # px kept from his head / a caption / a header
GREEN, RED = (0x2E, 0xAD, 0x5B), (0xE0, 0x3E, 0x3E)
EXP_SFX = dict(flow='whoosh', compare='ding', checklist='click', dont='hit', stack='pop', trend='riser')
EXP_SCREEN_OK = {'north', 'realty', 'umesh'}           # end-card words allowed although he may not say them
EXP_TYPES = ('flow', 'compare', 'checklist', 'dont', 'stack', 'trend', 'tip', 'cta', 'map')
EXP_FAR_EM, EXP_SELFIE_EM = (56, 84), (48, 68)          # v9c MEDIUM text (px em at 1080 wide): hard min, max
EXP_FAR_EM_PREF, EXP_SELFIE_EM_PREF = 60, 52            # the size range: far 60-84 (never < 56), selfie 52-68 (never < 48)
EXP_TIP_EM = (64, 80)                                   # tip panels 64-80 px
EXP_FAR_ICON, EXP_SELFIE_ICON = (90, 130), (70, 100)    # icon sizes
EXP_FAR_W, EXP_SELFIE_W, EXP_TIP_W, EXP_MAP_W = (0.35, 0.60), (0.40, 0.65), (0.0, 0.70), (0.60, 0.70)   # width / frame
EXP_FAR_PANEL_W = 0.35                                  # far: at least 35 % of the frame wide
EXP_MAX_W = 0.70                                        # nothing wider than 70 % of the frame (tip / map); others 60-65 %
EXP_SIDE_W = (0.28, 0.45)                               # far: tall narrow layouts beside him (icon above text)
EXP_FREE_AREA = 0.55                                    # far: at most 55 % of its free area
EXP_MAP_AR = 16 / 9.0                                   # the map card is never wider than 16:9
EXP_BODY_FACE = 0.15                                    # face < 15 % of the height: far framing - his body stays free
EXP_POP_F, EXP_OUT_F = 8, 6                             # pop 85 -> 108 -> 100 % in 8 frames; fade out 6 frames
EXP_GAP_HEAD = 16
EXP_SFX = dict(flow='whoosh', compare='ding', checklist='click', dont='hit', stack='pop', trend='riser', tip='ding', cta='pop', map='whoosh')
EXP_SCREEN_OK = {'north', 'realty', 'umesh', 'patel', 'where', 'every', 'journey', 'finds', 'home', 'openstreetmap', 'contributors', '0404', '748', '528', '©'}
_EXP_SPR = {}
_MAP = {}
_ATTR = {}
_BOARD = {}
STICKER_D = 0.6
_TAG = {}
LABEL_ARTICLES = {'the', 'a', 'an'}
LABEL_BAD_START = {'with', 'of', 'to', 'for', 'in', 'on', 'at', 'by', 'from', 'and', 'or', 'but', 'not', 'no', 'is', 'are'}
LABEL_BAD_END = {'the', 'a', 'an', 'of', 'to', 'with', 'for', 'and', 'or', 'in', 'on', 'at', 'by', 'from', 'is', 'are', 'not', 'your', 'my', 'this', 'that'}
LABEL_DROP = {'the', 'a', 'an', 'that', 'so', 'really', 'very'}


def _pm_over(dst, src, x, y):
    """premultiplied src over premultiplied dst (both float32 BGRA), clipped."""
    h, w = src.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    d = dst[y0:y1, x0:x1]
    d[:] = s + d * (1 - s[..., 3:4])


def _pm_scaled(dst, src, cx, cy, sc, mul=1.0):
    if mul <= 0.004 or sc <= 0.02:
        return
    if abs(sc - 1) > 1e-3:
        src = cv2.resize(src, (max(1, int(round(src.shape[1] * sc))), max(1, int(round(src.shape[0] * sc)))),
                         interpolation=cv2.INTER_LINEAR)
    if mul < 0.999:
        src = src * mul
    _pm_over(dst, src, cx - src.shape[1] / 2.0, cy - src.shape[0] / 2.0)


def _pop(k):
    """frames since a part appeared -> (scale, alpha): 85 -> 108 -> 100 % in about 8 frames, alpha in 3 frames."""
    if k < 0:
        return 0.0, 0.0
    if k < 5:
        s = 0.85 + 0.23 * ease_out(k / 5.0)
    elif k < EXP_POP_F:
        s = 1.08 - 0.08 * ease_io((k - 5) / float(EXP_POP_F - 5))
    else:
        s = 1.0
    return s, min(1.0, (k + 1) / 3.0)


def exp_text_lines(text, em, narrow):
    """<= 3 words; one line, or (narrow) two lines split at a space / after a hyphen with the smallest width."""
    t = text.upper().strip()
    f = font('blk', em)
    opts = [[t]]
    if narrow:
        cuts = [i for i, c in enumerate(t) if c in ' -']
        for i in cuts:
            a, b = (t[:i + 1], t[i + 1:]) if t[i] == '-' else (t[:i], t[i + 1:])
            if a.strip() and b.strip():
                opts.append([a.strip(), b.strip()])
    best = min(opts, key=lambda ls: max(f.getlength(x) for x in ls) + (0 if len(ls) == 1 else 1))
    return best


_EXP_SPR = {}


def exp_panel(part, em, layout, nlines, icon_px=0, border=None, wfix=None, hfix=None, bg=True, align='center'):
    """v9b node: white rounded 20 px panel, soft shadow, an orange line-icon (or a photo), his words in navy
    Montserrat Black on 1-3 lines, a small orange accent under the words. Returns (pm sprite with margin M, info)."""
    key = (part.get('text'), part.get('icon'), part.get('image'), em, layout, nlines, icon_px, border, wfix, hfix, bg,
           align)
    if key in _EXP_SPR:
        return _EXP_SPR[key]
    M = 26
    f = font('blk', em)
    ch = cap_h('blk', em)
    lines = exp_lines(part['text'], em, nlines) if part.get('text') else []
    lh = ch + 0.30 * em
    tw_ = max([f.getlength(x) for x in lines] or [0])
    th = (len(lines) * lh - 0.30 * em) if lines else 0
    padx, pady = 0.40 * em, 0.30 * em
    thumb = None
    if part.get('image') and icon_px:
        im = cv2.imread(part['image'])
        if im is not None:
            im, _ = crop_borders(im)
            tw2, th2 = int(round(1.5 * icon_px)), int(icon_px)
            h0, w0 = im.shape[:2]
            sc = max(tw2 / float(w0), th2 / float(h0))
            im = cv2.resize(im, (int(w0 * sc) + 1, int(h0 * sc) + 1), interpolation=cv2.INTER_AREA)
            y_, x_ = (im.shape[0] - th2) // 2, (im.shape[1] - tw2) // 2
            thumb = Image.fromarray(cv2.cvtColor(im[y_:y_ + th2, x_:x_ + tw2], cv2.COLOR_BGR2RGB))
    ip = int(icon_px) if (part.get('icon') and thumb is None and icon_px) else 0
    iw, ih = (thumb.size if thumb is not None else (ip, ip))
    gap = 0.24 * em if (iw and lines) else 0
    acc = 0.26 * em if (lines and bg) else 0
    if layout == 'row':
        pw = padx * 2 + iw + gap + tw_
        ph = pady * 2 + max(ih, th + acc)
    else:
        pw = padx * 2 + max(iw, tw_)
        ph = pady * 2 + ih + gap + th + acc
    if wfix:
        pw = max(pw, wfix)
    if hfix:
        ph = max(ph, hfix)
    pw, ph = int(math.ceil(pw)), int(math.ceil(ph))
    Wd, Hd = pw + 2 * M, ph + 2 * M
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    if bg:
        m = Image.new('L', (Wd, Hd), 0)
        ImageDraw.Draw(m).rounded_rectangle([M, M, M + pw - 1, M + ph - 1], EXP_PANEL_R, fill=255)
        im = Image.alpha_composite(im, _soft_shadow(m, 14, 0.45, 8))
        pn = Image.new('RGBA', (Wd, Hd), WHITE + (255,))
        pn.putalpha(m)
        im = Image.alpha_composite(im, pn)
    d = ImageDraw.Draw(im)
    if border:
        bw_ = max(6, int(round(0.08 * em)))
        d.rounded_rectangle([M, M, M + pw - 1, M + ph - 1], EXP_PANEL_R, outline=tuple(border) + (255,), width=bw_)
    if layout == 'row':
        cont_w = iw + gap + tw_
        x0 = M + (pw - cont_w) / 2.0 if align == 'center' else M + padx
        ix, iy = x0, M + (ph - acc - ih) / 2.0
        tx0, ty0 = x0 + iw + gap, M + (ph - acc - th) / 2.0
        tcx = None
    else:
        ix, iy = M + (pw - iw) / 2.0, M + (ph - acc - ih - gap - th) / 2.0
        tx0, ty0 = None, iy + ih + gap
        tcx = M + pw / 2.0
    if thumb is not None:
        tm = Image.new('L', thumb.size, 0)
        ImageDraw.Draw(tm).rounded_rectangle([0, 0, thumb.size[0] - 1, thumb.size[1] - 1], 16, fill=255)
        im.paste(thumb, (int(ix), int(iy)), tm)
    elif ip:
        im.alpha_composite(line_icon(part['icon'], ip, ORANGE, sw=8.0), (int(ix), int(iy)))
    for j, ln in enumerate(lines):
        yb = ty0 + j * lh + ch
        if tcx is not None:
            d.text((tcx, yb), ln, font=f, fill=NAVY + (255,), anchor='ms')
        else:
            d.text((tx0, yb), ln, font=f, fill=NAVY + (255,), anchor='ls')
    if acc:
        aw = min(0.36 * pw, 2.4 * em)
        ay = M + ph - pady - acc * 0.55
        d.rounded_rectangle([M + pw / 2.0 - aw / 2.0, ay, M + pw / 2.0 + aw / 2.0, ay + max(6, 0.08 * em)], 4,
                            fill=ORANGE + (255,))
    # content rectangle (words + icon) for the depth check
    if layout == 'row':
        crect = (ix - M, min(iy, ty0) - M, tx0 + tw_ - M, max(iy + ih, ty0 + th) - M)
    else:
        crect = (min(ix, tcx - tw_ / 2.0) - M, iy - M, max(ix + iw, tcx + tw_ / 2.0) - M, ty0 + th - M)
    out = (pil_to_pm(im), dict(M=M, pw=pw, ph=ph, lines=lines, em=em, icon=ip, crect=crect))
    _EXP_SPR[key] = out
    if len(_EXP_SPR) > 500:
        _EXP_SPR.pop(next(iter(_EXP_SPR)))
    return out


def _disc(d_px, rgb, glyph, ring=WHITE):
    """round badge: coloured disc, white ring, white check / cross / digit / line-icon glyph (premultiplied)."""
    key = ('disc', d_px, rgb, glyph, ring)
    if key in _EXP_SPR:
        return _EXP_SPR[key]
    ss = 3
    D = d_px * ss
    pad = int(0.14 * D)
    im = Image.new('RGBA', (D + 2 * pad, D + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).ellipse([pad, pad, pad + D, pad + D], fill=255)
    im = Image.alpha_composite(im, _soft_shadow(m, 10 * ss, 0.45, 4 * ss))
    d = ImageDraw.Draw(im)
    d.ellipse([pad, pad, pad + D, pad + D], fill=tuple(ring) + (255,))
    r_ = int(0.07 * D)
    d.ellipse([pad + r_, pad + r_, pad + D - r_, pad + D - r_], fill=tuple(rgb) + (255,))
    w_ = int(0.11 * D)
    c = lambda x, y: (pad + x * D, pad + y * D)
    if glyph == 'check':
        d.line([c(0.27, 0.52), c(0.44, 0.68), c(0.74, 0.34)], fill=WHITE + (255,), width=w_, joint='curve')
    elif glyph == 'cross':
        d.line([c(0.32, 0.32), c(0.68, 0.68)], fill=WHITE + (255,), width=w_)
        d.line([c(0.68, 0.32), c(0.32, 0.68)], fill=WHITE + (255,), width=w_)
    elif glyph and re.fullmatch(r'\d+', glyph):
        d.text((pad + D / 2.0, pad + D / 2.0 + 0.03 * D), glyph, font=font('blk', int(0.62 * D)), fill=WHITE + (255,),
               anchor='mm')
    elif glyph:
        ic = line_icon(glyph, int(0.58 * D), WHITE, sw=8)
        im.alpha_composite(ic, (int(pad + 0.21 * D), int(pad + 0.21 * D)))
    im = im.resize((im.size[0] // ss, im.size[1] // ss), Image.LANCZOS)
    out = pil_to_pm(im)
    _EXP_SPR[key] = out
    return out


def _tile(part, T):
    """stack item: white rounded square tile with a big orange icon."""
    key = ('tile', part.get('icon') or part.get('tile_icon'), T)
    if key in _EXP_SPR:
        return _EXP_SPR[key]
    M = 20
    im = Image.new('RGBA', (T + 2 * M, T + 2 * M), (0, 0, 0, 0))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([M, M, M + T - 1, M + T - 1], EXP_PANEL_R + 6, fill=255)
    im = Image.alpha_composite(im, _soft_shadow(m, 12, 0.45, 7))
    pn = Image.new('RGBA', im.size, WHITE + (255,))
    pn.putalpha(m)
    im = Image.alpha_composite(im, pn)
    ip = int(0.70 * T)
    im.alpha_composite(line_icon(part.get('icon') or part.get('tile_icon') or 'star', ip, ORANGE, sw=8.0),
                       (M + (T - ip) // 2, M + (T - ip) // 2))
    out = pil_to_pm(im)
    _EXP_SPR[key] = out
    return out


def exp_variants(ex, selfie=False):
    """layouts tried for a type: (orientation, node layout, max lines)."""
    t = ex['type']
    # v9c: 's' = swap (one panel / row at a time, the next swaps in on its word, the same place);
    # 'v' + 'col' = the tall narrow layouts for a side area (icon above text, vertical flow, stacked compare)
    if t == 'flow':
        return [('h', 'row', 2), ('h', 'col', 2), ('h', 'col', 3), ('v', 'row', 1), ('v', 'row', 2), ('v', 'col', 2),
                ('v', 'col', 3), ('s', 'row', 1), ('s', 'row', 2), ('s', 'col', 2), ('s', 'col', 3)]
    if t == 'compare':
        return [('h', 'col', 2), ('h', 'col', 3), ('v', 'row', 1), ('v', 'row', 2), ('v', 'col', 2), ('v', 'col', 3),
                ('s', 'row', 1), ('s', 'row', 2), ('s', 'col', 2), ('s', 'col', 3)]
    if t == 'checklist':                                    # the ticks carry it: icons optional
        return [('v', 'row', 1), ('v', 'row', 2), ('v', 'row', 1, 'noicon'), ('v', 'row', 2, 'noicon'),
                ('s', 'row', 1, 'noicon'), ('s', 'row', 2, 'noicon')]
    if t == 'cta':
        return [('v', 'row', 1), ('v', 'row', 2), ('v', 'col', 2), ('v', 'col', 3), ('s', 'row', 1), ('s', 'row', 2),
                ('s', 'col', 2), ('s', 'col', 3)]
    if t == 'dont':
        return [('h', 'row', 1), ('h', 'row', 2), ('v', 'col', 2), ('v', 'col', 3), ('h', 'col', 2)]
    if t == 'stack':
        return [('v', 'row', 1), ('v', 'row', 2), ('v', 'col', 2), ('h', 'row', 2)]
    if t == 'trend':
        return [('h', 'row', 2), ('h', 'row', 3), ('v', 'row', 2), ('v', 'row', 3)]
    if t == 'tip':
        return [('h', 'row', 1), ('h', 'row', 2), ('h', 'row', 3), ('v', 'col', 2), ('v', 'col', 3)]
    if t == 'map':                                          # v9c: never wider than 16:9
        return [('h', 'card', 1.78), ('h', 'card', 1.6), ('h', 'card', 1.45)]
    return [('h', 'row', 2)]


def exp_geom(ex, em, var, rule='far', minw=0):
    """v9b element layout of an explainer at text size em, a variant and a size rule ('far' / 'selfie').
    minw: the explainer is made at least this wide (it fills its free area). -> dict(w, h, elems, ...)"""
    orient, lay, nl = var[:3]
    t = ex['type']
    parts = ex['parts']
    if len(var) > 3 and var[3] == 'noicon':
        parts = [dict(p, icon=None, tile_icon=p.get('icon')) for p in parts]
    S = exp_sizes(em, rule)
    ic = S['icon']
    els = []
    A = max(64, int(1.0 * em))                               # arrow gap
    minw = min(minw, EXP_MAX_W * W)

    def panel(p, **kw):
        return exp_panel(p, em, lay, nl, icon_px=ic, **kw)
    if t in ('flow', 'compare'):
        n = len(parts)
        G = A if t == 'flow' else max(int(0.25 * em), 24)
        pw0 = 0 if orient == 'h' else max(0, minw - (60 if t == 'compare' else 0))
        sp = [panel(p) for p in parts]
        swap = orient == 's'
        if orient == 'h':
            need = max(pw0, (minw - G * (n - 1)) / float(n) if minw else 0)
            pw = max([i['pw'] for _, i in sp] + [need])
            ph = max(i['ph'] for _, i in sp)
            sp = [panel(p, wfix=pw, hfix=ph) for p in parts]
        else:
            pw = max([i['pw'] for _, i in sp] + [pw0, minw])
            ph = max(i['ph'] for _, i in sp)
            sp = [panel(p, wfix=pw, hfix=ph) for p in parts]
        mg = int(0.35 * S['vstamp']) if t == 'compare' else 0
        x = y = mg
        for k, (s_, i) in enumerate(sp):
            els.append(dict(kind='panel', part=k, spr=s_, cx=x + i['pw'] / 2.0, cy=y + i['ph'] / 2.0, pw=i['pw'],
                            ph=i['ph'], M=i['M'], crect=i['crect'], swap=swap, nxt=(k + 1 if k + 1 < n else None)))
            if swap:
                continue                                         # v9c swap: every panel in the same place
            if orient == 'h':
                x += i['pw'] + G
            else:
                y += i['ph'] + G
        if t == 'flow':
            for k in (range(1, len(els)) if not swap else []):
                a, b = els[k - 1], els[k]
                if orient == 'h':
                    p0, p1 = (a['cx'] + a['pw'] / 2.0 + 10, a['cy']), (b['cx'] - b['pw'] / 2.0 - 10, b['cy'])
                else:
                    p0, p1 = (a['cx'], a['cy'] + a['ph'] / 2.0 + 8), (b['cx'], b['cy'] - b['ph'] / 2.0 - 8)
                els.append(dict(kind='arrow', part=k, p0=p0, p1=p1, sw=max(10, int(0.14 * em))))
        else:
            a, b = els[0], els[1]
            dd = S['vstamp']
            for k, e in enumerate((a, b)):
                good = bool(parts[k].get('good')) or (k == 0 and not parts[k].get('bad') and
                                                      not any(p.get('good') for p in parts))
                e['good'] = good
                els.append(dict(kind='verdict', part=k, spr=_disc(dd, GREEN if good else RED, 'check' if good else 'cross'),
                                cx=e['cx'] + e['pw'] / 2.0 - 0.30 * dd, cy=e['cy'] - e['ph'] / 2.0 + 0.05 * dd,
                                good=good, of=k, swap=swap, nxt=e['nxt']))
    elif t in ('checklist', 'cta'):
        f = font('blk', em)
        ch = cap_h('blk', em)
        cb = int(1.0 * em) if t == 'checklist' else S['icon']
        ipx = (S['icon'] if t == 'checklist' and any(p.get('icon') for p in parts) else 0)
        padx, pady = int(0.45 * em), int(0.35 * em)
        gap_ = int(0.30 * em)
        rows = []
        for p in parts:
            ls = exp_lines(p['text'], em, nl)
            tw_ = max(f.getlength(x) for x in ls)
            th = len(ls) * (ch + 0.30 * em) - 0.30 * em
            rows.append((ls, tw_, th))
        colm = lay == 'col'                                   # v9c tall narrow: the disc / box above the words
        if colm:
            ipx = 0
            rh = [cb + gap_ + th + int(0.24 * em) for ls, tw_, th in rows]
            pw = padx * 2 + int(max([r[1] for r in rows] + [cb]))
        else:
            rh = [max(cb, ipx, th) + int(0.24 * em) for ls, tw_, th in rows]
            pw = padx * 2 + cb + gap_ + (ipx + gap_ if ipx else 0) + int(max(r[1] for r in rows))
        pw = max(pw, minw)
        rg = int(0.22 * em)
        swap = orient == 's'
        ph = pady * 2 + (max(rh) if swap else sum(rh) + rg * (len(rows) - 1))
        bg, bi = exp_panel(dict(text=''), em, 'col', 1, wfix=pw, hfix=ph)
        steps = None
        if not swap and len(rows) > 1:                        # v9c: the panel grows row by row (no empty slot)
            steps = []
            for n_ in range(1, len(rows) + 1):
                ph_ = int(pady * 2 + sum(rh[:n_]) + rg * (n_ - 1))
                sp_, _ = exp_panel(dict(text=''), em, 'col', 1, wfix=pw, hfix=ph_)
                steps.append((sp_, ph_ / 2.0 - ph / 2.0))
        els.append(dict(kind='panel', part=0, spr=bg, cx=pw / 2.0, cy=ph / 2.0, pw=pw, ph=ph, M=bi['M'], static=True,
                        crect=(0, 0, 0, 0), steps=steps))
        y = pady
        for k, (p, (ls, tw_, th), h_) in enumerate(zip(parts, rows, rh)):
            cy = y + h_ / 2.0
            spr = exp_panel(dict(text=p['text']), em, 'col', nl, bg=False)
            if colm:                                          # disc on top, the words centred under it
                yb = cy - h_ / 2.0 + int(0.12 * em)
                e = dict(kind='row', part=k, spr=spr[0], inf=spr[1], x=(pw - tw_) / 2.0, cy=yb + cb + gap_ + th / 2.0,
                         box=(pw / 2.0 - cb / 2.0, yb, pw / 2.0 + cb / 2.0, yb + cb), cta=(t == 'cta'), tw=tw_, swap=swap)
            else:
                x_t = padx + cb + gap_ + (ipx + gap_ if ipx else 0)
                e = dict(kind='row', part=k, spr=spr[0], inf=spr[1], x=x_t, cy=cy,
                         box=(padx, cy - cb / 2.0, padx + cb, cy + cb / 2.0), cta=(t == 'cta'), tw=tw_, swap=swap)
            if t == 'cta':
                gl = p.get('icon') or 'phone'
                e['disc'] = _disc(cb, ORANGE, gl)
                e['dcy'] = (e['box'][1] + e['box'][3]) / 2.0
            elif ipx and p.get('icon'):
                e['icon'] = pil_to_pm(line_icon(p['icon'], ipx, ORANGE, sw=8.0))
                e['ix'] = padx + cb + gap_
            els.append(e)
            if not swap:
                y += h_ + rg
    elif t == 'dont':
        a = parts[0]
        sa, ia = exp_panel(a, em, lay, nl, icon_px=ic, wfix=minw if len(parts) == 1 or orient == 'v' else None)
        sd = S['xstamp']
        top = int(0.42 * sd)
        e0 = dict(kind='panel', part=0, spr=sa, cx=ia['pw'] / 2.0, cy=top + ia['ph'] / 2.0, pw=ia['pw'], ph=ia['ph'],
                  M=ia['M'], avoid=True, crect=ia['crect'])
        els.append(e0)
        w, h = ia['pw'] + int(0.30 * sd), top + ia['ph']
        cr = ia['crect']
        y_mid = e0['cy'] - ia['ph'] / 2.0 + (cr[1] + cr[3]) / 2.0
        els.append(dict(kind='strike', part=0, p0=(e0['cx'] - ia['pw'] / 2.0 + 0.5 * ia['M'] + cr[0] - 6, y_mid),
                        p1=(e0['cx'] - ia['pw'] / 2.0 + cr[2] + 6, y_mid), sw=max(14, int(0.16 * em))))
        els.append(dict(kind='stamp', part=1 if len(parts) > 1 and parts[1].get('stamp') else 0,
                        spr=_disc(sd, RED, 'cross'), cx=e0['cx'] + ia['pw'] / 2.0 - 0.15 * sd, cy=top + 0.05 * sd))
        ins = [k for k, p in enumerate(parts) if k and not p.get('stamp')]
        if ins:
            k = ins[0]
            sb, ib = exp_panel(parts[k], em, lay, nl, icon_px=ic, border=ORANGE)
            if orient == 'h':
                x1 = w + A
                els.append(dict(kind='panel', part=k, spr=sb, cx=x1 + ib['pw'] / 2.0, cy=e0['cy'], pw=ib['pw'],
                                ph=ib['ph'], M=ib['M'], crect=ib['crect']))
                els.append(dict(kind='arrow', part=k, p0=(w + 4, e0['cy']), p1=(x1 - 10, e0['cy']), sw=max(10, int(0.14 * em))))
            else:
                y1 = h + A
                els.append(dict(kind='panel', part=k, spr=sb, cx=e0['cx'], cy=y1 + ib['ph'] / 2.0, pw=ib['pw'],
                                ph=ib['ph'], M=ib['M'], crect=ib['crect']))
                els.append(dict(kind='arrow', part=k, p0=(e0['cx'], h + 6), p1=(e0['cx'], y1 - 8), sw=max(10, int(0.14 * em))))
    elif t == 'stack':
        it = next((p for p in parts if p.get('items')), parts[-1])
        n = int(it.get('count') or 3)
        T = S['tile']
        gap = int(0.22 * T)
        rw = n * T + (n - 1) * gap
        drop = int(0.18 * T)
        lab = [k for k, p in enumerate(parts) if p.get('text')]
        sps = [(k, exp_panel(dict(text=parts[k]['text']) if parts[k] is it else parts[k], em, lay, nl, icon_px=ic,
                             wfix=minw if orient == 'v' else None)) for k in lab]
        if orient == 'v':
            w = max([rw, minw] + [i['pw'] for _, (s_, i) in sps])
            y = drop
            for q in range(n):
                els.append(dict(kind='tile', part=parts.index(it), q=q, spr=_tile(it, T),
                                cx=(w - rw) / 2.0 + q * (T + gap) + T / 2.0, cy=y + T / 2.0, T=T))
            y += T + int(0.25 * em)
            for k, (s_, i) in sps:
                els.append(dict(kind='panel', part=k, spr=s_, cx=w / 2.0, cy=y + i['ph'] / 2.0, pw=i['pw'], ph=i['ph'],
                                M=i['M'], crect=i['crect']))
                y += i['ph'] + int(0.2 * em)
        else:
            x = 0
            ph_ = max([T] + [i['ph'] for _, (s_, i) in sps])
            for k, (s_, i) in sps:
                els.append(dict(kind='panel', part=k, spr=s_, cx=x + i['pw'] / 2.0, cy=drop + ph_ / 2.0, pw=i['pw'],
                                ph=i['ph'], M=i['M'], crect=i['crect']))
                x += i['pw'] + int(0.35 * em)
            for q in range(n):
                els.append(dict(kind='tile', part=parts.index(it), q=q, spr=_tile(it, T), cx=x + q * (T + gap) + T / 2.0,
                                cy=drop + ph_ / 2.0, T=T))
    elif t == 'trend':                                      # a real chart panel: chart + his words beside it
        f = font('blk', em)
        ch = cap_h('blk', em)
        lab = [k for k, p in enumerate(parts) if p.get('text')]
        lines = [(k, exp_lines(parts[k]['text'], em, nl)) for k in lab]
        lh = ch + 0.30 * em
        tws = [max(f.getlength(x) for x in ls) for k, ls in lines]
        lab_h = sum(len(ls) * lh - 0.30 * em for k, ls in lines) + 0.45 * em * (len(lines) - 1)
        pad = int(0.42 * em)
        chh = max(S['chart_h'] - 2 * pad, lab_h, 2.4 * em)
        lab_w = max(tws or [0])
        if orient == 'h':
            cw_ = max(3.6 * em, minw - 3 * pad - lab_w)
            pw, ph = int(cw_ + lab_w + 3 * pad), int(chh + 2 * pad)
            gx0, gy0 = pad, pad
            lx0, ly0 = 2 * pad + cw_, (ph - lab_h) / 2.0
        else:
            cw_ = max(lab_w, 3.6 * em, minw - 2 * pad)
            pw, ph = int(cw_ + 2 * pad), int(chh + lab_h + 3 * pad)
            gx0, gy0 = pad, pad
            lx0, ly0 = pad, 2 * pad + chh
        bg, bi = exp_panel(dict(text=''), em, 'col', 1, wfix=pw, hfix=ph)
        els.append(dict(kind='panel', part=0, spr=bg, cx=pw / 2.0, cy=ph / 2.0, pw=pw, ph=ph, M=bi['M'], static=True,
                        crect=(0, 0, 0, 0)))
        up = ex.get('dir', 'up') != 'down'
        ys = [0.86, 0.66, 0.72, 0.40, 0.10] if up else [0.10, 0.34, 0.26, 0.58, 0.88]
        pts = [(gx0 + cw_ * (0.05 + 0.88 * q / 4.0), gy0 + chh * yy) for q, yy in enumerate(ys)]
        els.append(dict(kind='chart', part=0, pts=pts, grid=(gx0, gy0, gx0 + cw_, gy0 + chh), up=up, sw=13,
                        rider=_disc(int(max(70, 0.95 * em)), GREEN if up else RED, 'house')))
        y = ly0
        for (k, ls), tw_ in zip(lines, tws):
            spr = exp_panel(dict(text=parts[k]['text']), em, 'col', nl, bg=False)
            hh = len(ls) * lh - 0.30 * em
            els.append(dict(kind='text', part=k, spr=spr[0], inf=spr[1], cx=lx0 + tw_ / 2.0, cy=y + hh / 2.0))
            y += hh + 0.45 * em
    elif t == 'tip':                                         # the TIP number badge + his words
        bad = next((p for p in parts if p.get('n')), parts[0])
        lab = [p for p in parts if p.get('text') and not re.fullmatch(r'\d+', p['text'].strip())]
        D = S['disc']
        kb, kl = parts.index(bad), (parts.index(lab[0]) if lab else 0)
        sl, il = exp_panel(lab[0] if lab else dict(text=''), em, 'col', nl, icon_px=0)
        if orient == 'h':
            need = max(0, minw - D - int(0.25 * em))
            if need > il['pw']:
                sl, il = exp_panel(lab[0], em, 'col', nl, icon_px=0, wfix=need)
            h = max(D, il['ph'])
            dsc = dict(kind='disc', part=kb, spr=_disc(D, ORANGE, str(bad.get('n'))), cx=D / 2.0, cy=h / 2.0)
            pnl = dict(kind='panel', part=kl, spr=sl, cx=D + 0.25 * em + il['pw'] / 2.0, cy=h / 2.0, pw=il['pw'],
                       ph=il['ph'], M=il['M'], crect=il['crect'])
        else:
            dsc = dict(kind='disc', part=kb, spr=_disc(D, ORANGE, str(bad.get('n'))), cx=il['pw'] / 2.0, cy=D / 2.0)
            pnl = dict(kind='panel', part=kl, spr=sl, cx=il['pw'] / 2.0, cy=D + 0.2 * em + il['ph'] / 2.0,
                       pw=il['pw'], ph=il['ph'], M=il['M'], crect=il['crect'])
        if lab:                                                  # v9c: the panel grows out of the badge (no empty box)
            pnl['grow'] = (dsc['cx'] - pnl['cx'], dsc['cy'] - pnl['cy'])
            els.append(pnl)
        els.append(dsc)                                          # the badge on top
    elif t == 'map':
        ar = float(nl)
        cw = clamp(max(minw, EXP_MAP_W[0] * W), EXP_MAP_W[0] * W, EXP_MAP_W[1] * W)   # v9c: 60-70 % of the width
        chh = cw / ar
        els.append(dict(kind='map', part=0, cx=cw / 2.0, cy=chh / 2.0, cw=int(cw), ch=int(chh), em=em))
    # bounding box (panels incl. ~16 px of shadow); shift so it starts at (0, 0)
    xs, ys_ = [0], [0]
    for e in els:
        if e['kind'] == 'panel':
            xs += [e['cx'] - e['pw'] / 2.0 - 16, e['cx'] + e['pw'] / 2.0 + 16]
            ys_ += [e['cy'] - e['ph'] / 2.0 - 12, e['cy'] + e['ph'] / 2.0 + 22]
        elif e['kind'] in ('disc', 'verdict', 'stamp', 'tile'):
            r_ = e['spr'].shape[0] / 2.0
            xs += [e['cx'] - r_, e['cx'] + r_]
            ys_ += [e['cy'] - r_, e['cy'] + r_]
        elif e['kind'] == 'map':
            xs += [e['cx'] - e['cw'] / 2.0 - 16, e['cx'] + e['cw'] / 2.0 + 16]
            ys_ += [e['cy'] - e['ch'] / 2.0 - 6, e['cy'] + e['ch'] / 2.0 + 8]   # v9c: a tight box (soft shadow)
    ox, oy = -min(xs), -min(ys_)
    for e in els:
        for k_ in ('cx', 'x', 'ix'):
            if k_ in e:
                e[k_] += ox
        if 'cy' in e:
            e['cy'] += oy
        for k_ in ('p0', 'p1'):
            if k_ in e:
                e[k_] = (e[k_][0] + ox, e[k_][1] + oy)
        if 'box' in e:
            b = e['box']
            e['box'] = (b[0] + ox, b[1] + oy, b[2] + ox, b[3] + oy)
        if 'pts' in e:
            e['pts'] = [(x_ + ox, y_ + oy) for x_, y_ in e['pts']]
            g = e['grid']
            e['grid'] = (g[0] + ox, g[1] + oy, g[2] + ox, g[3] + oy)
    Wb, Hb = max(xs) - min(xs), max(ys_) - min(ys_)
    # the visible width (panels only, no shadow) for the size rules
    vis = [e for e in els if e['kind'] in ('panel', 'map', 'tile', 'disc')]
    vx0 = min([e['cx'] - (e.get('pw') or e.get('cw') or e['spr'].shape[1] * 0.8) / 2.0 for e in vis] or [0])
    vx1 = max([e['cx'] + (e.get('pw') or e.get('cw') or e['spr'].shape[1] * 0.8) / 2.0 for e in vis] or [0])
    return dict(w=int(math.ceil(Wb)), h=int(math.ceil(Hb)), elems=els, em=em, var=var, rule=rule, sizes=S,
                vis_w=vx1 - vx0, icon=(S['icon'] if t in ('flow', 'compare', 'dont', 'cta') or
                                       (t == 'checklist' and any(p.get('icon') for p in parts)) or
                                       (t == 'stack') else 0), tile=S['tile'] if t == 'stack' else 0)


def _sb_cells(line):
    s = line.strip()
    if not s.startswith('|'):
        return None
    cells = [c.strip() for c in s.strip('|').split('|')]
    return cells


def parse_part(txt):
    """'WELL-PRESENTED {sparkle} @well-presented <photo.jpg> [good] x3 [up] [stamp] [items]' -> part dict."""
    p = dict(raw=txt)
    m = re.search(r'\{([a-z\-]+)\}', txt)
    if m:
        p['icon'] = m.group(1)
    m = re.search(r'@([^{}<>\[\]]+?)(?=\s*(?:\{|<|\[|\bx\d+\b|$))', txt)
    if m:
        p['at'] = m.group(1).strip()
    m = re.search(r'<([^>]+)>', txt)
    if m:
        p['image'] = m.group(1).strip()
    m = re.search(r'\bx(\d+)\b', txt)
    if m:
        p['count'] = int(m.group(1))
    m = re.search(r'\[n(\d+)\]', txt)
    if m:
        p['n'] = int(m.group(1))
    for fl in ('good', 'bad', 'up', 'down', 'stamp', 'items'):
        if re.search(r'\[%s\]' % fl, txt):
            p[fl] = True
    t = re.sub(r'\{[^}]*\}|<[^>]*>|\[[^\]]*\]|\bx\d+\b', '', txt)
    t = re.sub(r'@.*$', '', t).strip()
    p['text'] = t
    return p


def read_storyboard(path):
    """storyboard.md table: | time | his exact words | the idea in plain words | visual type | words on screen |
    position | why this helps a viewer |  - 'words on screen' holds the parts, separated by ' ; '."""
    rows = []
    for ln in open(path, encoding='utf-8'):
        c = _sb_cells(ln)
        if not c or len(c) < 7:
            continue
        if c[0].lower().startswith('time') or set(c[0]) <= set('-: '):
            continue
        typ = c[3].strip().lower()
        rows.append(dict(time=c[0], words=c[1], idea=c[2], type=typ, screen=c[4], position=c[5], why=c[6],
                         parts=[parse_part(x) for x in c[4].split(' ; ') if x.strip()] if typ in EXP_TYPES + ('photo',)
                         else []))
    for r in rows:
        if r['type'] == 'map':
            for p in r['parts']:
                p['suburb'] = p.get('suburb') or p['text'].title()
    return rows


def storyboard_to_items(rows, base):
    """storyboard choices -> plan.json items (explainer types; photo cards; card rows are checked against the plan)."""
    items = []
    for r in rows:
        if r['type'] in EXP_TYPES:
            it = dict(type=r['type'], start=r['words'], idea=r['idea'], why=r['why'], position=r['position'],
                      parts=[{k: v for k, v in p.items() if k != 'raw'} for p in r['parts']], sb=True)
            if r['type'] == 'trend':
                it['dir'] = 'down' if any(p.get('down') for p in r['parts']) else 'up'
            for p in it['parts']:
                if p.get('image') and not os.path.isabs(p['image']):
                    p['image'] = os.path.join(base, p['image'])
            items.append(it)
        elif r['type'] == 'photo':
            for p in r['parts']:
                if p.get('image'):
                    items.append(dict(type='photo', start=p.get('at') or r['words'], image=p['image'],
                                      label=dict(text=p['text'], icon=p.get('icon')) if p.get('text') else None,
                                      sb=True))
    return items


def _find_from(P, phrase, k0=0):
    """phrase he says -> (first word index, last word index) in P.words at or after word k0 ("#n" = n-th time)."""
    occ = 1
    m = re.match(r'^(.*)#(\d+)$', phrase.strip())
    if m:
        phrase, occ = m.group(1), int(m.group(2))
    target = _wcore(phrase)
    if not target:
        return None
    cores = [_wcore(w['w']) for w in P.words]
    starts, s_ = [], ''
    for c_ in cores:
        starts.append(len(s_))
        s_ += c_
    pos = starts[k0] if k0 < len(starts) else len(s_)
    found = 0
    while True:
        k = s_.find(target, pos)
        if k < 0:
            return None
        if k in starts:
            found += 1
            if found == occ:
                i = starts.index(k)
                j = max(q for q in range(len(starts)) if starts[q] < k + len(target))
                return i, j
        pos = k + 1


def v9_schedule(P, G):
    """explainer items -> output times. Each part on its own word; the explainer starts on its first part's word,
    stays 2.0-4.5 s, never overlaps a photo card / floor plan (cards before it end earlier, never < 2.0 s)."""
    fpsf = float(P.fps)
    P.exps, P.exp_log, P.exp_skipped = [], [], []
    if not getattr(P, 'exp_on', False):
        return
    items = list(G['items'])
    A = map_assets()                                          # v9b: a suburb he names in darwin_map.json -> a map
    have = {(p.get('suburb') or p.get('text', '')).lower() for it in items if it['type'] == 'map' for p in it['parts']}
    if A.get('sub'):
        for nm in A['sub']:
            if nm.lower() in have:
                continue
            ws = nm.split()
            for k in range(len(P.words) - len(ws) + 1):
                seg = [P.words[k + j]['w'].strip(',.?!') for j in range(len(ws))]
                if [x.lower() for x in seg] == [x.lower() for x in ws] and \
                        (seg[0][:1].isupper() and (nm.lower() not in COMMON_SUBURB_WORDS or
                                                   (k and core(P.words[k - 1]['w']) in ('in', 'at', 'of')))):
                    items.append(dict(type='map', start=' '.join(seg), parts=[dict(text=' '.join(seg).upper(),
                                                                                    suburb=nm, at=' '.join(seg))],
                                      idx=len(items), auto=True))
                    P.exp_log.append('map: he names %s at %.2fs -> map card' % (nm, P.words[k]['so']))
                    break
    for it in items:
        if it['type'] not in EXP_TYPES:
            continue
        name = '%s "%s"' % (it['type'], ' / '.join(p.get('text', '') for p in it['parts']))
        a = _find_from(P, str(it['start']))
        if a is None:
            P.exp_skipped.append((it, 'his words "%s" not found in the take used' % it['start']))
            continue
        k0 = a[0]
        parts, bad = [], None
        kk = k0
        for p in it['parts']:
            ph = p.get('at') or p.get('text', '')
            ij = _find_from(P, ph, kk) if ph else None
            if ij is None and ph:
                ij = _find_from(P, ph, k0)
            if ij is None:
                bad = 'part "%s": "%s" not said after "%s"' % (p.get('text'), ph, it['start'])
                break
            q = dict(p)
            q['k'] = ij[0]
            q['t_word'] = P.words[ij[0]]['so']
            parts.append(q)
            kk = ij[0]
        if bad:
            P.exp_skipped.append((it, bad))
            continue
        if any(it['parts'][j].get('text') and len(it['parts'][j]['text'].split()) > 4 for j in range(len(parts))):
            P.exp_skipped.append((it, 'more than 4 words in a box'))
            continue
        tw0 = min(q['t_word'] for q in parts)
        t0 = max(0.0, tw0 - 1.0 / fpsf)
        for q in parts:
            q['t'] = max(t0, q['t_word'] - 1.0 / fpsf)
        last = max(q['t'] for q in parts)
        t1 = min(max(t0 + EXP_D_PREF, last + EXP_HOLD), t0 + EXP_D_MAX)
        ex = dict(item=it, type=it['type'], parts=parts, t0=t0, t1=t1, name=name, dir=it.get('dir', 'up'),
                  idx=len(P.exps))
        if it['type'] == 'map':                              # v9c: the map is up 2.5-3.5 s
            ex['t1'] = t1 = min(max(t1, t0 + 2.5), t0 + 3.5)
        if it['type'] == 'compare':
            ex['t_verdict'] = min(max(last + 0.55, t1 - 1.0), t1 - 0.45)
        if it['type'] == 'dont':
            sp = [q for q in parts if q.get('stamp')]
            ex['t_cross'] = parts[0]['t'] + 0.12
            ex['t_stamp'] = sp[0]['t'] if sp else parts[0]['t'] + 0.75
            t1 = max(t1, ex['t_stamp'] + 1.0)
            ex['t1'] = min(t1, t0 + EXP_D_MAX)
        for q in parts:                                      # stack: the items drop one by one on his next words
            if it['type'] == 'stack' and (q.get('items') or q is parts[-1]):
                n_ = int(q.get('count') or 3)
                ts_, kk_ = [q['t']], q['k']
                while len(ts_) < n_:
                    kk_ += 1
                    if kk_ < len(P.words) and P.words[kk_]['so'] >= ts_[-1] + 0.4:
                        ts_.append(P.words[kk_]['so'] - 1.0 / fpsf)
                    elif kk_ >= len(P.words) or P.words[kk_]['so'] > ts_[0] + 1.6:
                        ts_.append(ts_[-1] + 0.4)
                q['item_t'] = ts_[:n_]
        for k in range(1, len(parts)):                       # beat: the arrow / empty box of the next part
            gap = parts[k]['t'] - parts[k - 1]['t']           # comes halfway through a long wait
            if gap > 2.2 and it['type'] in ('flow', 'checklist', 'dont'):
                parts[k]['beat'] = parts[k - 1]['t'] + gap / 2.0
        if last - t0 > EXP_D_MAX - 0.6:
            P.exp_skipped.append((it, 'its parts span %.1f s (> %.1f s on screen)' % (last - t0, EXP_D_MAX)))
            continue
        P.exps.append(ex)
    P.exps.sort(key=lambda e: e['t0'])
    keep = []
    for ex in P.exps:                                        # one explainer at a time; the earlier one ends first
        if keep and keep[-1]['t1'] > ex['t0'] - 0.05:
            pv = keep[-1]
            need = pv['t0'] + EXP_D_MIN + 0.05 - ex['t0']
            if 0 < need <= 0.25:                                 # start a few frames after its word (<= 0.3 s)
                ex['t0'] += need
                for q in ex['parts']:
                    q['t'] = max(q['t'], ex['t0'])
                if 't_cross' in ex:
                    ex['t_cross'] = max(ex['t_cross'], ex['t0'] + 0.12)
            if ex['t0'] - 0.05 - pv['t0'] >= EXP_D_MIN - 1e-6 and max(q['t'] for q in pv['parts']) < ex['t0'] - 0.5:
                pv['t1'] = ex['t0'] - 0.05
                if 't_verdict' in pv:
                    pv['t_verdict'] = min(pv['t_verdict'], pv['t1'] - 0.45)
            else:
                P.exp_skipped.append((ex['item'], 'starts %.2fs, before "%s" can be up 2.0 s' % (ex['t0'], pv['name'])))
                continue
        keep.append(ex)
    P.exps = keep
    for ex in P.exps:                                        # never over a photo card / the floor plan
        ex['t1'] = min(ex['t1'], P.speech_end - 0.05)
        for c in P.gfx_cards:
            if c['t0'] < ex['t1'] and c['t1'] > ex['t0']:
                need = c['t0'] + CARD_MIN_ON + 0.2 + 0.05 - ex['t0']
                if c['t0'] < ex['t0'] and 0 < need <= 0.25 and min(q['t_word'] for q in ex['parts']) + 0.28 >= ex['t0'] + need:
                    ex['t0'] += need                                 # starts a few frames after its word
                    for q in ex['parts']:
                        q['t'] = max(q['t'], ex['t0'])
                    for k_ in ('t_cross', 't_stamp'):
                        if k_ in ex:
                            ex[k_] = max(ex[k_], ex['t0'] + 0.12)
                if c['t0'] < ex['t0']:
                    c['t1'] = max(c['t0'] + CARD_MIN_ON + 0.2, ex['t0'] - 0.05)
                    if c['t1'] > ex['t0'] - 0.05:
                        ex['clash'] = 'card %s %.2fs needs >= 2.0 s, explainer at %.2fs' % (
                            os.path.basename(c['image']), c['t0'], ex['t0'])
                else:
                    ex['t1'] = min(ex['t1'], c['t0'] - 0.05)
    bad = [ex for ex in P.exps if ex.get('clash') or ex['t1'] - ex['t0'] < EXP_D_MIN - 1e-6]
    for ex in bad:
        P.exp_skipped.append((ex['item'], 'no 2.0 s free of a photo card / the floor plan (%s)' % ex.get('clash', '')))
    P.exps = [ex for ex in P.exps if ex not in bad]
    for k, ex in enumerate(P.exps):
        ex['idx'] = k


def exp_busy(P, pad=0.0):
    return [(ex['t0'] - pad, ex['t1'] + pad) for ex in getattr(P, 'exps', [])]


def exp_wide(P):
    """no zoom change under an explainer: the framing stays as filmed (WIDE) - the most room, a steady layout."""
    if not getattr(P, 'exps', None):
        return False
    changed = False
    for ex in P.exps:
        a, b = ex['t0'] - 0.1, ex['t1'] + 0.1
        new = []
        for z in P.zones:
            if z['t1'] <= a or z['t0'] >= b or (z['z'] <= 1.0 + 1e-3 and not z.get('shift')):
                new.append(z)
                continue
            aa, bb = max(z['t0'], a), min(z['t1'], b)
            if aa - z['t0'] < 0.3:
                aa = z['t0']
            if z['t1'] - bb < 0.3:
                bb = z['t1']
            if aa > z['t0']:
                new.append(dict(z, t0=z['t0'], t1=aa))
            new.append(dict(z, t0=aa, t1=bb, z=1.0, level='WIDE', shift=0.0))
            if bb < z['t1']:
                new.append(dict(z, t0=bb, t1=z['t1']))
            changed = True
        P.zones = new
    if changed:
        merged = []
        for z in P.zones:
            if merged and abs(merged[-1]['z'] - z['z']) < 1e-3 and abs(merged[-1].get('shift', 0) - z.get('shift', 0)) < 1:
                merged[-1]['t1'] = z['t1']
            else:
                merged.append(z)
        P.zones = merged
        refresh_crops(P)
    return changed


def exp_masks(P, upright, need):
    """person masks (grid 180x320, True = him) of the output frames 'need' (same framing as the render)."""
    out = {}
    seg = Segmenter()
    if not seg.ok:
        return out
    lut, _ = P.grade
    rd = FrameReader(upright, (360, 640))
    seg_i, src_i, out_i = 0, 0, 0
    segs = P.tl.segs
    last = max(need) if need else -1
    try:
        while seg_i < len(segs) and out_i <= last:
            fr = rd.read()
            if fr is None:
                break
            fa, fb = segs[seg_i]
            if src_i >= fa:
                if out_i in need:
                    t = out_i / float(P.fps)
                    seg.reset()
                    Mb, _ = xforms(P, t)
                    Ms = Mb.copy()
                    Ms[:, 2] /= 3.0
                    img = cv2.LUT(cv2.warpAffine(fr, Ms, (360, 640), flags=cv2.INTER_LINEAR,
                                                 borderMode=cv2.BORDER_REFLECT_101), lut)
                    m = seg(img) > 0.45
                    out[out_i] = cv2.resize(m.astype(np.uint8), (180, 320), interpolation=cv2.INTER_NEAREST) > 0
                out_i += 1
                if src_i + 1 >= fb:
                    seg_i += 1
            src_i += 1
    finally:
        rd.close()
        seg.close()
    return out


def _head_rect(f, gap=EXP_GAP_HEAD):
    w_, h_ = f[2] - f[0], f[3] - f[1]
    return (f[0] - 0.16 * w_ - gap, f[1] - 0.12 * h_ - gap, f[2] + 0.16 * w_ + gap, f[3] + 0.05 * h_ + gap)


def _grid_rect(B, r, val=True):
    g = EXP_GRID
    x0, y0 = int(max(0, math.floor(r[0] / g))), int(max(0, math.floor(r[1] / g)))
    x1, y1 = int(min(B.shape[1], math.ceil(r[2] / g))), int(min(B.shape[0], math.ceil(r[3] / g)))
    if x1 > x0 and y1 > y0:
        B[y0:y1, x0:x1] = val


def _shift_grid(m, dx, dy):
    """shift a bool grid by (dx, dy) cells (content moves by +dx, +dy)."""
    out = np.zeros_like(m)
    hh, ww = m.shape
    xs0, xs1 = max(0, -dx), min(ww, ww - dx)
    ys0, ys1 = max(0, -dy), min(hh, hh - dy)
    if xs1 > xs0 and ys1 > ys0:
        out[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx] = m[ys0:ys1, xs0:xs1]
    return out


def _fits(B, wc, hc):
    """top-left cells where a wc x hc box is free in B (True = blocked)."""
    hh, ww = B.shape
    if wc > ww or hc > hh:
        return np.zeros((0, 2), int)
    I = np.zeros((hh + 1, ww + 1), np.int32)
    I[1:, 1:] = np.cumsum(np.cumsum(B.astype(np.int32), 0), 1)
    S = I[hc:, wc:] - I[:-hc, wc:] - I[hc:, :-wc] + I[:-hc, :-wc]
    ys, xs = np.where(S == 0)
    return np.stack([xs, ys], 1)


def v9_layout(P, upright):
    """C. AUTO LAYOUT: per explainer, the free areas (his person mask + face box of every frame it is up, moved by the
    follow offset; captions, headers, hook / title; Instagram safe zones) -> the biggest size (text >= 48 px, at
    most 80 % of the width) and the best place for this framing (far: above his head / beside his body; standing:
    the side he is not facing; selfie: the clearest side area or the band under his chin). If it only fits where the
    header is, the header steps back while the explainer is up."""
    if not getattr(P, 'exps', None):
        return
    fpsf = float(P.fps)
    need = set()
    for ex in P.exps:
        f0, f1 = int(math.floor(ex['t0'] * fpsf)), int(math.ceil(ex['t1'] * fpsf))
        need |= set(range(f0, f1 + 1, 2))
    masks = exp_masks(P, upright, need)
    if not masks:
        P.exp_log.append('no segmentation model - free areas from the face box only')
    gh, gw = H // EXP_GRID, W // EXP_GRID
    selfie = getattr(P, 'face_h', 0) >= SELFIE_FACE_H
    far = getattr(P, 'face_h', 0) < 0.15
    for ex in P.exps:
        f0, f1 = int(math.floor(ex['t0'] * fpsf)), int(math.ceil(ex['t1'] * fpsf))
        fr = list(range(f0, f1 + 1))
        faces = [face_any(P, i / fpsf) for i in fr]
        cs = np.array([((f[0] + f[2]) / 2.0, (f[1] + f[3]) / 2.0) if f else (np.nan, np.nan) for f in faces])
        ok = ~np.isnan(cs[:, 0])
        if ok.any():
            ref = np.nanmedian(cs, axis=0)
            cs[~ok] = ref
            kx = np.exp(-0.5 * (np.arange(-12, 13) / 5.0) ** 2)
            kx /= kx.sum()
            sm = np.stack([np.convolve(np.pad(cs[:, j], 12, mode='edge'), kx, mode='valid') for j in (0, 1)], 1)
            fm = 15 if selfie else EXP_FOLLOW_MAX                  # selfie: only a gentle follow (captions below)
            off = np.clip(sm - ref, -fm, fm)
            if ex['type'] == 'map' and not selfie:           # v9c: the far map card stands still (it tucks behind him)
                off = np.zeros_like(off)
        else:
            off = np.zeros((len(fr), 2))
        ex['follow'] = off                                     # per frame (dx, dy) - he moves, it follows gently
        ex['f0'] = f0
        Bb = np.zeros((gh, gw), bool)                          # his body (person mask)
        Bh = np.zeros((gh, gw), bool)                          # his face / head (+ gap)
        for j, i in enumerate(fr):
            dx, dy = int(round(-off[j][0] / EXP_GRID)), int(round(-off[j][1] / EXP_GRID))
            if i in masks:
                m = np.zeros((gh, gw), bool)
                mm = masks[i]
                m[:min(gh, mm.shape[0]), :min(gw, mm.shape[1])] = mm[:gh, :gw]
                m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
                Bb |= _shift_grid(m, dx, dy)
            f = faces[j]
            if f is not None:
                hm = np.zeros((gh, gw), bool)
                _grid_rect(hm, _head_rect(f))
                if i in masks:                                   # his hair / head as the mask sees it
                    m = np.zeros((gh, gw), bool)
                    mm = masks[i]
                    m[:min(gh, mm.shape[0]), :min(gw, mm.shape[1])] = mm[:gh, :gw]
                    hr = _head_rect(f, 0)
                    sub = np.zeros_like(m)
                    _grid_rect(sub, (hr[0] - 40, hr[1] - 80, hr[2] + 40, hr[3]))
                    m &= sub
                    m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
                    hm |= m
                Bh |= _shift_grid(hm, dx, dy)
        mx, my = float(np.abs(off[:, 0]).max()) if len(off) else 0.0, float(np.abs(off[:, 1]).max()) if len(off) else 0.0
        Bs = np.zeros((gh, gw), bool)                           # static: safe zones, captions, hook, title
        Bs[:int(math.ceil((IG_TOP * H + 22 + my) / EXP_GRID)), :] = True
        Bs[int((IG_BOTTOM * H - 8 - my) / EXP_GRID):, :] = True
        Bs[:, :int(math.ceil((0.035 * W + mx) / EXP_GRID))] = True
        Bs[:, int((0.965 * W - mx) / EXP_GRID):] = True
        Bs[int(0.45 * H / EXP_GRID) - 2:, int((IG_RIGHT * W - 6 - mx) / EXP_GRID):] = True
        g = EXP_GAP_CAP
        Bs0 = Bs.copy()                                          # without the captions (they may move below)
        capw = [c for c in P.caps if c['t0'] < ex['t1'] + 0.1 and c['t1'] > ex['t0'] - 0.1]
        for c in capw:
            r = c['box_rect']
            _grid_rect(Bs, (r[0] - g - mx, r[1] - g - my - 6, r[2] + g + mx, r[3] + g + my + 6))
        for b in P.bigwords:
            if b['t0'] < ex['t1'] and b['t1'] > ex['t0']:
                r = b['rect']
                _grid_rect(Bs, (r[0] - g - mx, r[1] - g - my, r[2] + g + mx, r[3] + g + my))
        if P.hook_on and ex['t0'] < P.hook_t1 + 0.3:
            r = P.hb['rect'] if P.hb else (P.hookbox['rect'] if P.hookbox else None)
            if r:
                _grid_rect(Bs, (r[0] - g, r[1] - g, r[2] + g, r[3] + g))
        ti = getattr(P, 'title', None)
        if ti is not None and ex['t0'] < TITLE_T1 + 0.3:
            r = ti['rect']
            _grid_rect(Bs, (r[0] - g, r[1] - g, r[2] + g, r[3] + g))
            _grid_rect(Bs0, (r[0] - g, r[1] - g, r[2] + g, r[3] + g))
        for b in P.bigwords:
            if b['t0'] < ex['t1'] and b['t1'] > ex['t0']:
                r = b['rect']
                _grid_rect(Bs0, (r[0] - g - mx, r[1] - g - my, r[2] + g + mx, r[3] + g + my))
        one = {}
        for c in capw:                                           # a moved caption: one row if it fits (>= 60 px),
            e_ = c['em']                                         # else two rows at 60 px - the least height
            while e_ > 60 and cap_row_w(P, c['words'], e_) > CAP_MAXW - 52:
                e_ -= 2
            if cap_row_w(P, c['words'], e_) <= CAP_MAXW - 52:
                one[id(c)] = (e_, [list(c['words'])], cap_h('blk', e_) + 0.22 * e_ + 32)
            else:
                rr = cap_rows(P, c['words'], 60)
                if rr:
                    ch_ = cap_h('blk', 60)
                    one[id(c)] = (60, rr, ch_ + 0.22 * 60 + 32 + (len(rr) - 1) * (ch_ + 0.42 * 60))
        caph = max([one[id(c)][2] if id(c) in one else c['box_rect'][3] - c['box_rect'][1] for c in capw] or [0])
        Bmv = Bs0.copy()                                         # the caption moves just below the explainer
        _grid_rect(Bmv, (0, CAP_MAX_Y - caph - g - my, W, H))
        Bhd = np.zeros((gh, gw), bool)                          # headers up while it is up
        hds = [h for h in P.gfx_heads if not h.get('hidden') and h['t0'] < ex['t1'] + 0.2 and h['t1'] > ex['t0'] - 0.2]
        for h in hds:
            r = h['rect']
            _grid_rect(Bhd, (r[0] - g - mx, r[1] - g - my, r[2] + g + mx, r[3] + g + my))
        fs_ok = [f for f in faces if f is not None]
        fmed = tuple(np.median(np.array(fs_ok), axis=0)) if fs_ok else (W * 0.4, H * 0.3, W * 0.6, H * 0.45)
        face_dir = 0.0
        ts_ = [x for x in P.samples if x.get('face') and P.tl.o2s(ex['t0']) - 0.2 <= x['t'] <= P.tl.o2s(ex['t1']) + 0.2]
        lms = [x['face']['lm'] for x in ts_ if x['face'].get('lm')]
        if lms:
            face_dir = float(np.median([(l[2][0] - (l[0][0] + l[1][0]) / 2.0) / max(1.0, abs(l[1][0] - l[0][0]))
                                        for l in lms]))
        fh_ = np.median([f[3] - f[1] for f in fs_ok]) / H if fs_ok else 0.0
        far_ex = (not selfie) and fh_ < EXP_BODY_FACE                # v9c: far framing -> his body / hands stay free
        ex['posture'] = 'selfie' if selfie else ('far' if far_ex else 'standing')
        ex['far_body'] = far_ex
        if far_ex:
            rule0 = 'far'
            passes = [('free', Bb | Bh | Bs | Bhd, 0, rule0)]
            if hds:
                passes.append(('free, header steps back', Bb | Bh | Bs, 4, rule0))
            if ex['type'] == 'map':                                   # the map card may tuck behind his hair (depth)
                Bf = np.zeros((gh, gw), bool)
                for j, i in enumerate(fr):
                    f = faces[j]
                    if f is not None:
                        dx, dy = int(round(-off[j][0] / EXP_GRID)), int(round(-off[j][1] / EXP_GRID))
                        fm_ = np.zeros((gh, gw), bool)
                        _grid_rect(fm_, (f[0] - 4, f[1] - 2, f[2] + 4, f[3] + 4))
                        Bf |= _shift_grid(fm_, dx, dy)
                ftop = min(f[1] for f in fs_ok) - 2 - my if fs_ok else H
                Bbl = Bb.copy()
                Bbl[:max(0, int(ftop // EXP_GRID)), :] = False        # his hair / the top of his head: the card may go behind
                passes.append(('free, the map tucks behind his hair (depth)', Bbl | Bf | Bs | Bhd, 2, rule0))
                if os.environ.get('NR_EXP_DEBUG'):
                    Bm_ = Bbl | Bf | Bs | Bhd
                    cv2.imwrite(os.path.join(os.environ['NR_EXP_DEBUG'], 'mapdepth_%02d.png' % ex['idx']),
                                (~Bm_).astype(np.uint8) * 255)
                    log('      [exp debug] map depth: ftop %.0f, free rows per column max %d' % (
                        ftop, int(max((~Bm_).sum(0)))))
        else:
            rule0 = 'selfie'                                          # selfie / close: the v9b chest-band rules
            passes = [('free', Bb | Bh | Bs | Bhd, 0, rule0)]
            if hds:
                passes.append(('free, header steps back', Bb | Bh | Bs, 4, rule0))
            if ex['type'] == 'map':                                   # v9c: the map in the chest band, the captions pause
                passes.append(('chest band, the captions pause for the map', Bh | Bs0 | Bhd, 0, rule0))
            else:
                passes.append(('chest band (on his body, never his head)', Bh | Bs | Bhd, 0 if selfie else 14, rule0))
                if hds:
                    passes.append(('chest band, header steps back', Bh | Bs, 6 if selfie else 18, rule0))
                if capw:                                              # under his chin: the caption moves just below
                    passes.append(('under his chin, the caption moves just below it', Bh | Bmv | Bhd, 2 if selfie else 16,
                                   rule0))
        if os.environ.get('NR_EXP_DEBUG'):                     # free-area map: white = free
            dbg = np.dstack([~(Bb | Bh | Bs | Bhd), ~(Bb | Bh | Bs), ~(Bh | Bs)]).astype(np.uint8) * 255
            cv2.imwrite(os.path.join(os.environ['NR_EXP_DEBUG'], 'free_%02d_%s.png' % (ex['idx'], ex['type'])), dbg)
            log('      [exp debug] %s: face %.3f, caph %.0f, my %.0f, mx %.0f, face med %s' % (
                ex['name'], fh_, caph, my, mx, [round(v) for v in fmed]))
        best = None
        af_min = 9.0
        ht = head_top(fmed)
        fcx, fcy = (fmed[0] + fmed[2]) / 2.0, (fmed[1] + fmed[3]) / 2.0
        for pname, B, pen, rule in passes:
            ehard, epref, ehi = exp_erange(ex, rule)
            wlo, whi = exp_wrange(ex, rule)
            for var in exp_variants(ex, selfie):
                narrow = far_ex and var[1] == 'col' and var[0] in ('v', 's') and ex['type'] in ('cta', 'checklist',
                                                                                                    'flow', 'compare')
                for em in range(ehi, ehard - 1, -2):
                    gm = exp_geom(ex, em, var, rule, minw=(EXP_SIDE_W[0] if narrow else wlo) * W)
                    if gm['vis_w'] > whi * W + 1 or gm['w'] > W - 2 * 0.035 * W:
                        continue
                    wc, hc = int(math.ceil(gm['w'] / EXP_GRID)), int(math.ceil(gm['h'] / EXP_GRID))
                    pos = _fits(B, wc, hc)
                    if not len(pos):
                        continue
                    bx = pos[:, 0] * EXP_GRID + gm['w'] / 2.0
                    by = pos[:, 1] * EXP_GRID + gm['h'] / 2.0
                    if selfie:
                        tx, ty = 0.44 * W, fmed[3] + 0.04 * H + gm['h'] / 2.0
                        score = -np.hypot((bx - tx) * 0.7, by - ty)
                    elif far_ex:
                        tx, ty = 0.44 * W, ht - 40 - gm['h'] / 2.0
                        score = -np.hypot(bx - tx, (by - ty) * 1.2) - 260 * (by + gm['h'] / 2.0 > ht)
                    else:
                        side = -1 if face_dir > 0.06 else (1 if face_dir < -0.06 else 0)
                        score = -np.abs(by - fcy) - 0.5 * np.abs(np.abs(bx - fcx) - (fmed[2] - fmed[0]) - gm['w'] / 2.0)
                        if side:
                            score = score - 300 * (np.sign(bx - fcx) == side)
                    if narrow and gm['vis_w'] < wlo * W - 1:       # narrower than 35 %: only beside him
                        side_ok = (pos[:, 0] * EXP_GRID + gm['w'] <= fmed[0] - 20) | (pos[:, 0] * EXP_GRID >= fmed[2] + 20)
                        if not side_ok.any():
                            continue
                        score = np.where(side_ok, score, -1e9)
                    k = int(np.argmax(score))
                    px_, py_ = float(pos[k][0] * EXP_GRID), float(pos[k][1] * EXP_GRID)
                    bonus = 0.0
                    if far_ex and py_ + gm['h'] <= ht:                   # far: above his head or beside him
                        bonus = 24.0
                    elif far_ex and (px_ + gm['w'] <= fmed[0] - 20 or px_ >= fmed[2] + 20):
                        bonus = 20.0
                    elif not selfie and not far_ex and (px_ + gm['w'] <= fmed[0] or px_ >= fmed[2]):
                        bonus = 16.0                                     # standing: beside him
                    val = min(em, 72) - pen + bonus - (24 if var[0] == 's' else 0)   # swap: only when nothing else fits
                    if em < epref:
                        val -= 30                                        # under the size range: last resort
                    if far_ex and ex['type'] not in ('map',):           # at most 55 % of its free area
                        fr0 = _free_rect(B, (px_, py_, px_ + gm['w'], py_ + gm['h']))
                        af = gm['w'] * gm['h'] / max(1.0, float((fr0[2] - fr0[0]) * (fr0[3] - fr0[1])))
                        if em >= epref:
                            af_min = min(af_min, af)
                        if af > EXP_FREE_AREA + 1e-6:
                            val -= 40 + 200 * (af - EXP_FREE_AREA)
                    if best is None or val > best[0] + 1e-6:
                        best = (val, pname, var, em, gm, px_, py_, B, rule)
        if best is None:
            ex['skip'] = 'no free area for any layout at the minimum size (his head and body, captions, header, safe zones)'
            continue
        _, pname, var, em, gm, x, y, Bsel, rule = best
        ex['af_min'] = af_min
        ex['side_narrow'] = far_ex and gm['vis_w'] < exp_wrange(ex, rule)[0] * W - 1
        fr_ = _free_rect(Bsel, (x, y, x + gm['w'], y + gm['h']))
        ex['free_rect'] = fr_
        ex['rule'] = rule
        ex.update(geom=gm, em=em, var=var, xy=(x, y), place=pname,
                  rect=(x, y, x + gm['w'], y + gm['h']))
        cx, cy = x + gm['w'] / 2.0, y + gm['h'] / 2.0
        ht = head_top(fmed)
        if y + gm['h'] <= ht:
            where = 'above his head'
        elif cx < fmed[0]:
            where = 'left of his body'
        elif cx > fmed[2]:
            where = 'right of his body'
        elif y >= fmed[3]:
            where = 'under his chin' if selfie else 'lower area'
        else:
            where = 'beside him'
        ex['where'] = where
        ex['yield'] = 'header steps back' in pname
        if 'caption moves' in pname:                            # caption just below it, inside the safe zones
            ex['cap_move'] = True
            for c in capw:
                if id(c) in one and one[id(c)][2] < c['box_rect'][3] - c['box_rect'][1] - 0.5:
                    e_, rr, hb_ = one[id(c)]
                    c['em'], c['rows'] = e_, rr
                    c['w'] = max(cap_row_w(P, r_, e_) for r_ in rr)
                    c['line_h'] = cap_h('blk', e_) + 0.42 * e_
                    c.pop('kc', None)
                    P.capcache = {}
                    top = min(y + gm['h'] + my + g, CAP_MAX_Y - hb_)
                    c['box_rect'] = (CAP_CX - c['w'] / 2 - 26, top, CAP_CX + c['w'] / 2 + 26, top + hb_)
                    c['cy'] = top + hb_ / 2.0
                else:
                    hb_ = c['box_rect'][3] - c['box_rect'][1]
                    top = min(y + gm['h'] + my + g, CAP_MAX_Y - hb_)
                    dy_ = top - c['box_rect'][1]
                    r = c['box_rect']
                    c['box_rect'] = (r[0], r[1] + dy_, r[2], r[3] + dy_)
                    c['cy'] += dy_
                c['moved_v9'] = True
                c.pop('_strip', None)
                P.cap_moved = getattr(P, 'cap_moved', []) + [(c['t0'], c['t1'])]
            ex['where'] = 'under his chin (caption moved below)'
        if ex['yield']:
            for h in hds:
                h.setdefault('yields', []).append((ex['t0'] - 5.0 / fpsf, ex['t1'] + 1.0 / fpsf))
        if 'captions pause' in pname:                            # v9c: no caption while the map is up
            P.cap_pause = getattr(P, 'cap_pause', []) + [(ex['t0'] - 1.0 / fpsf, ex['t1'] + 1.0 / fpsf)]
            ex['where'] = 'in the chest band under his chin (captions pause %.1f s)' % (ex['t1'] - ex['t0'])
        if ex['type'] == 'map':
            v9c_map_spots(ex, Bb, gm, x, y, 'tucks behind' in pname)
            if 'tucks behind' in pname:
                ex['map_depth'] = True
                ex['where'] = 'above his head (the card tucks behind his hair)'
    skipped = [ex for ex in P.exps if ex.get('skip')]
    for ex in skipped:
        P.exp_skipped.append((ex['item'], ex['skip']))
    P.exps = [ex for ex in P.exps if not ex.get('skip')]
    v9b_pick_depth(P, masks)


def hdr_yield(P, h, t):
    """v9: 1 = header shown, 0 = it stepped back for an explainer (4-frame fade each way)."""
    ys = h.get('yields')
    if not ys:
        return 1.0
    fpsf = float(P.fps)
    v = 1.0
    for a, b in ys:
        if a <= t < b:
            return 0.0
        if a - 4.0 / fpsf <= t < a:
            v = min(v, (a - t) * fpsf / 4.0)
        if b <= t < b + 4.0 / fpsf:
            v = min(v, (t - b) * fpsf / 4.0)
    return v


def _arrow(ov, p0, p1, u, sw, rgb):
    """an arrow that draws itself (u 0..1), orange with a white outline; on a uint8 BGRA layer."""
    if u <= 0.01:
        return
    x0, y0 = p0
    x1, y1 = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u
    L_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    hl = min(0.45 * L_, 2.4 * sw)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    tip = (x1, y1)
    a1 = (x1 - hl * math.cos(ang - 0.55), y1 - hl * math.sin(ang - 0.55))
    a2 = (x1 - hl * math.cos(ang + 0.55), y1 - hl * math.sin(ang + 0.55))
    col = tuple(int(v) for v in rgb[::-1]) + (255,)
    for c_, w_ in (((255, 255, 255, 255), sw + 8), (col, sw)):
        pts = np.int32([[x0, y0], [tip[0] - 0.5 * hl * math.cos(ang), tip[1] - 0.5 * hl * math.sin(ang)]])
        cv2.line(ov, tuple(pts[0]), tuple(pts[1]), c_, w_, cv2.LINE_AA)
        if u > 0.35:
            hd = np.int32([tip, a1, a2])
            if w_ > sw:
                cv2.polylines(ov, [hd], True, c_, 8, cv2.LINE_AA)
            cv2.fillPoly(ov, [hd], c_, cv2.LINE_AA)


def _ov_to_pm(ov):
    a = ov[..., 3:4].astype(np.float32) / 255.0
    pm = np.empty(ov.shape, np.float32)
    pm[..., :3] = ov[..., :3].astype(np.float32)      # cv2 AA on a clear layer = premultiplied colour
    pm[..., 3:] = a
    return pm


def v9_draw(P, img, t, out_i, bl, stats):
    """v9b: draw the explainer that is up at t (at most one): hero size, pop / breathing / fade, depth board."""
    if not getattr(P, 'exps', None):
        return
    fpsf = float(P.fps)
    ex = next((e for e in P.exps if e['t0'] <= t < e['t1']), None)
    if ex is None:
        return
    gm = ex['geom']
    M = 60
    cw, chh = gm['w'] + 2 * M, gm['h'] + 2 * M
    can = np.zeros((chh, cw, 4), np.float32)
    ov = np.zeros((chh, cw, 4), np.uint8)
    kf = (t - ex['t0']) * fpsf
    uo = clamp((ex['t1'] - t) * fpsf / EXP_OUT_F, 0, 1)
    parts = ex['parts']
    S = gm['sizes']

    def pk(k):
        return (t - parts[k]['t']) * fpsf
    tv = ex.get('t_verdict')
    vk = (t - tv) * fpsf if tv is not None else -1
    t_txt = min(q['t'] for q in parts if q.get('text') and not re.fullmatch(r'\d+', q['text'].strip())) \
        if any(q.get('text') and not re.fullmatch(r'\d+', q['text'].strip()) for q in parts) else ex['t0']
    box_on, txt_on = False, False                            # v9c: no empty box - a panel only with its words

    def shown(e):                                            # v9c swap: the panel / row until the next one is in
        nx = e.get('nxt')
        return nx is None or not e.get('swap') or t < parts[nx]['t']
    for e in gm['elems']:
        k = e['part']
        kind = e['kind']
        if kind == 'panel':
            if e.get('static'):                              # the panel behind rows / a chart: with its first words
                q0 = (t - t_txt) * fpsf
                if q0 < 0:
                    continue
                s, a = _pop(q0)
                box_on = box_on or a > 0.05
                if e.get('steps'):                           # v9c: only as tall as the rows that are in
                    n_in = sum(1 for q in parts if q.get('text') and t >= q['t'])
                    spr_, dyy = e['steps'][max(0, min(len(e['steps']), n_in) - 1)]
                    _pm_scaled(can, spr_, e['cx'] + M, e['cy'] + dyy + M, s, a)
                    continue
            else:
                if not shown(e) or pk(k) < 0:
                    continue
                s, a = _pop(pk(k))
                txt_on = txt_on or a > 0.05
            if ex['type'] == 'compare' and vk >= 0 and not e.get('swap'):
                g = ease_out(clamp(vk / 7.0, 0, 1))
                if e.get('good'):
                    s *= 1.0 + 0.05 * g
                else:
                    a *= 1.0 - 0.30 * g
            cx_, cy_ = e['cx'], e['cy']
            if e.get('grow') is not None:                    # v9c tip: grows out of the badge with its words
                ug = ease_out(clamp(pk(k) / 6.0, 0, 1))
                cx_, cy_ = cx_ + e['grow'][0] * (1 - ug), cy_ + e['grow'][1] * (1 - ug)
            _pm_scaled(can, e['spr'], cx_ + M, cy_ + M, s, a)
        elif kind == 'arrow':
            bt = parts[k].get('beat')
            q_ = (t - bt) * fpsf if bt is not None else pk(k)
            u = ease_out(clamp((q_ + 1) / 7.0, 0, 1))
            if q_ >= -1:
                _arrow(ov, (e['p0'][0] + M, e['p0'][1] + M), (e['p1'][0] + M, e['p1'][1] + M), u, e['sw'], ORANGE)
        elif kind == 'disc':
            if pk(k) < 0:
                continue
            s, a = _pop(pk(k))
            _pm_scaled(can, e['spr'], e['cx'] + M, e['cy'] + M, s, a)
        elif kind == 'verdict':                              # a stamp that lands with a small bounce
            if e.get('swap'):                                # v9c swap: on its own panel, while it is shown
                if not shown(e):
                    continue
                q = pk(e['of']) - 4
            else:
                q = vk - (0 if e['good'] else 3)
            if q >= 0:
                s = 1.5 - 0.6 * ease_out(clamp(q / 4.0, 0, 1)) if q < 4 else 0.9 + 0.1 * ease_out_back(clamp((q - 4) / 4.0, 0, 1), 2.5)
                _pm_scaled(can, e['spr'], e['cx'] + M, e['cy'] + M, s * (1.05 if e['good'] else 1.0), min(1.0, (q + 1) / 2.0))
        elif kind == 'row':
            q = pk(k)
            if e.get('swap') and k + 1 < len(parts) and t >= parts[k + 1]['t']:
                continue                                     # swapped out: the next line takes its place (same frame)
            b = e['box']
            x0, y0, x1, y1 = [int(round(v + M)) for v in (b[0], b[1], b[2], b[3])]
            if q >= 0:                                       # v9c: no empty tick box before its words
                s, a = _pop(q)
                txt_on = txt_on or a > 0.05
                if e.get('cta'):
                    _pm_scaled(can, e['disc'], (b[0] + b[2]) / 2.0 + M, e.get('dcy', e['cy']) + M, s, a)
                else:
                    cv2.rectangle(ov, (x0, y0), (x1, y1), tuple(int(v) for v in NAVY[::-1]) + (255,), 7, cv2.LINE_AA)
                    sk, _ = _pop(q - 3)                       # a big green tick pops in
                    if sk > 0:
                        tk = _disc(int((x1 - x0) * 1.05), GREEN, 'check')
                        _pm_scaled(can, tk, (x0 + x1) / 2.0, (y0 + y1) / 2.0, sk, 1.0)
                if e.get('icon') is not None:
                    ic_ = e['icon']
                    _pm_scaled(can, ic_, e['ix'] + M + ic_.shape[1] / 2.0, e['cy'] + M, s, a)
                inf = e['inf']
                dx = -18 * (1 - ease_out(clamp(q / 6.0, 0, 1)))
                _pm_over(can, e['spr'] * a, e['x'] + M + dx - inf['M'] - 0.40 * inf['em'],
                         e['cy'] + M - inf['M'] - inf['ph'] / 2.0)
        elif kind == 'text':
            if pk(k) < 0:
                continue
            s, a = _pop(pk(k))
            txt_on = txt_on or a > 0.05
            _pm_scaled(can, e['spr'], e['cx'] + M, e['cy'] + M, s, a)
        elif kind == 'strike':                               # a thick red strike draws across the word
            q = (t - ex['t_cross']) * fpsf
            if q >= 0:
                u = ease_out(clamp(q / 7.0, 0, 1))
                a_, b_ = e['p0'], e['p1']
                p1 = (a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u)
                cv2.line(ov, (int(a_[0] + M), int(a_[1] + M)), (int(p1[0] + M), int(p1[1] + M)),
                         tuple(int(v) for v in RED[::-1]) + (240,), e['sw'], cv2.LINE_AA)
        elif kind == 'stamp':
            q = (t - ex['t_stamp']) * fpsf
            if q >= 0:
                s = 1.6 - 0.65 * ease_out(clamp(q / 4.0, 0, 1)) if q < 4 else (0.95 + 0.05 * ease_out_back(clamp((q - 4) / 4.0, 0, 1), 2.5))
                spr = e['spr']
                Mr = cv2.getRotationMatrix2D((spr.shape[1] / 2.0, spr.shape[0] / 2.0), 12, 1.0)
                spr = cv2.warpAffine(spr, Mr, (spr.shape[1], spr.shape[0]), flags=cv2.INTER_LINEAR)
                _pm_scaled(can, spr, e['cx'] + M, e['cy'] + M, s, min(1.0, (q + 1) / 2.0))
        elif kind == 'tile':                                 # big items drop in with a bounce, one per beat
            it_ = parts[k].get('item_t')
            q = (t - it_[e['q']]) * fpsf if it_ and e['q'] < len(it_) else pk(k) - 0.18 * fpsf * e['q']
            if q >= 0:
                u = clamp(q / 9.0, 0, 1)
                yb = -e['T'] * 0.35 * (1 - ease_out_back(u, 2.0))
                _pm_scaled(can, e['spr'], e['cx'] + M, e['cy'] + M + yb, 1.0, min(1.0, (q + 1) / 3.0))
        elif kind == 'chart':                                # thick line drawing itself, gradient fill, a rider
            q = (t - t_txt) * fpsf                           # v9c: with its panel and first words
            g = e['grid']
            gc = tuple(int(v) for v in WARM[::-1]) + (255,)
            if q >= 2:
                for yy in (0.25, 0.5, 0.75, 1.0):
                    y_ = int(g[1] + M + (g[3] - g[1]) * yy)
                    cv2.line(ov, (int(g[0] + M), y_), (int(g[2] + M), y_), gc, 3, cv2.LINE_AA)
            u = clamp((q - 3) / (0.9 * fpsf), 0, 1)
            if u > 0:
                pts = [(x_ + M, y_ + M) for x_, y_ in e['pts']]
                seg_ = _cut(pts, ease_out(u) * _plen(pts))
                col = (GREEN if e['up'] else RED)
                # soft gradient fill under the line
                poly = np.int32(list(seg_) + [(seg_[-1][0], g[3] + M), (seg_[0][0], g[3] + M)])
                fm = np.zeros((chh, cw), np.uint8)
                cv2.fillPoly(fm, [poly], 255, cv2.LINE_AA)
                yy_ = np.linspace(0, 1, chh, dtype=np.float32)[:, None]
                top_, bot_ = g[1] + M, g[3] + M
                grad = np.clip(1 - (np.arange(chh, dtype=np.float32)[:, None] - top_) / max(1.0, bot_ - top_), 0, 1)
                fa = (fm.astype(np.float32) / 255.0) * (0.10 + 0.32 * grad)
                fill = np.zeros((chh, cw, 4), np.float32)
                fill[..., 3] = fa
                for c_ in range(3):
                    fill[..., c_] = fa * col[2 - c_]
                can[:] = fill + can * (1 - fill[..., 3:4])
                cv2.polylines(ov, [np.int32(seg_)], False, (255, 255, 255, 255), e['sw'] + 8, cv2.LINE_AA)
                cv2.polylines(ov, [np.int32(seg_)], False, tuple(int(v) for v in col[::-1]) + (255,), e['sw'], cv2.LINE_AA)
                hx, hy = seg_[-1]
                if len(seg_) >= 2:
                    _arrow(ov, (seg_[-2][0], seg_[-2][1]), (hx, hy), 1.0, e['sw'], col)
                rd = e['rider']                              # a house riding the line
                ex['_rider'] = (hx, hy - rd.shape[0] * 0.55, rd)
        elif kind == 'map':
            draw_map_card(P, can, e, ex, t, M, fpsf)
            txt_on = True                                    # the map itself is the content
    if ov.any():
        pm = _ov_to_pm(ov)
        can = pm + can * (1 - pm[..., 3:4])
    if ex.get('_rider') is not None and ex['type'] == 'trend':
        hx, hy, rd = ex.pop('_rider')
        _pm_scaled(can, rd, hx, hy, 1.0, 1.0)
    # gentle 1-2 % breathing while on screen (not during the pop-in), exit fade 6 frames
    br = 1.0 + 0.012 * math.sin(2 * math.pi * max(0.0, t - ex['t0'] - 0.35) / 2.4) if kf > EXP_POP_F else 1.0
    if ex.get('map_depth'):
        br = 1.0
    if abs(br - 1.0) > 1e-4:
        can = _scale_canvas(can, br)
    a_all = ease_io(uo)
    if a_all < 0.999:
        can *= a_all
    j = int(clamp(out_i - ex['f0'], 0, len(ex['follow']) - 1))
    dx, dy = ex['follow'][j]
    X, Y = ex['xy'][0] + dx - M, ex['xy'][1] + dy - M
    al = can[..., 3]
    ys, xs = np.where(al > 0.10)
    if not len(xs):
        return
    r = (X + xs.min(), Y + ys.min(), X + xs.max() + 1, Y + ys.max() + 1)
    cm = getattr(P, 'cur_mask', None)
    al_vis = al
    if ex.get('map_depth') and cm is not None:               # v9c far map: his hair / head in front of the card
        hh_, ww_ = can.shape[:2]
        sx0, sy0 = int(max(0, X)), int(max(0, Y))
        sx1, sy1 = int(min(W, X + ww_)), int(min(H, Y + hh_))
        if sx1 > sx0 and sy1 > sy0:
            mm = cv2.GaussianBlur(cm[sy0:sy1, sx0:sx1, 0], (0, 0), 1.2)[..., None]
            can = can.copy()
            can[int(sy0 - Y):int(sy1 - Y), int(sx0 - X):int(sx1 - X)] *= (1 - mm)
            al_vis = can[..., 3]
    # depth: a soft board behind the explainer that tucks BEHIND his head / shoulders (person in front)
    dp = ex.get('depth')
    if dp is not None and cm is not None and a_all > 0.01:
        bx0, by0, bx1, by1 = [int(v) for v in (dp[0] + dx, dp[1] + dy, dp[2] + dx, dp[3] + dy)]
        bx0, by0, bx1, by1 = max(0, bx0), max(0, by0), min(W, bx1), min(H, by1)
        if bx1 > bx0 and by1 > by0:
            mreg = cm[by0:by1, bx0:bx1, 0]
            prev = ex.get('_mprev')
            fl = float(np.mean(np.abs(mreg - prev))) if prev is not None and prev.shape == mreg.shape else 0.0
            ex['_mprev'] = mreg.copy()
            stats.setdefault('depth_flick', []).append((t, ex['idx'], fl))
            if fl > 0.035:
                ex['_depth_off'] = True                      # the mask is unsteady here: no depth from now on
            if not ex.get('_depth_off') and t >= t_txt:      # v9c: the board only comes with the first words
                bu = min(1.0, (t - t_txt) * fpsf / 6.0) * a_all
                box_on = True
                board = _depth_board(bx1 - bx0, by1 - by0)
                keep = img[by0:by1, bx0:bx1].astype(np.float32)
                bl.blit(img, board * bu, bx0, by0, 1.0, 'explainer')
                mm = cv2.GaussianBlur(mreg, (0, 0), 1.2)[..., None]  # soft 2-3 px edge
                img[by0:by1, bx0:bx1] = (keep * mm + img[by0:by1, bx0:bx1].astype(np.float32) * (1 - mm)).astype(np.uint8)
                stats.setdefault('depth', []).append((t, ex['idx']))
    bl.blit(img, can, X, Y, 1.0, 'explainer')
    hp, under = 0, 0
    if box_on and not txt_on:                                # v9c: a box / board on screen with no words
        stats.setdefault('exp_empty', []).append((round(t, 3), ex['idx']))
    f = face_any(P, t)
    if f is not None:
        hr = _head_rect(f, 0)
        ix0, iy0 = int(max(r[0], hr[0], 0)), int(max(r[1], hr[1], 0))
        ix1, iy1 = int(min(r[2], hr[2], W)), int(min(r[3], hr[3], H))
        if ix1 > ix0 and iy1 > iy0:
            sub = al_vis[int(iy0 - Y):int(iy1 - Y), int(ix0 - X):int(ix1 - X)] > 0.10
            fb = np.zeros((iy1 - iy0, ix1 - ix0), bool)
            fx0, fy0 = int(max(f[0], ix0)), int(max(f[1], iy0))
            fx1, fy1 = int(min(f[2], ix1)), int(min(f[3], iy1))
            if fx1 > fx0 and fy1 > fy0:
                fb[fy0 - iy0:fy1 - iy0, fx0 - ix0:fx1 - ix0] = True
            if cm is not None and not ex.get('map_depth'):  # (the far map may tuck behind his hair, never his face)
                fb |= cm[iy0:iy1, ix0:ix1, 0] > 0.5
            hp = int((sub[:fb.shape[0], :fb.shape[1]] & fb[:sub.shape[0], :sub.shape[1]]).sum())
    if cm is not None:                                       # text / icons under his person mask (depth: must be 0)
        x0c, y0c, x1c, y1c = int(max(r[0], 0)), int(max(r[1], 0)), int(min(r[2], W)), int(min(r[3], H))
        if x1c > x0c and y1c > y0c:
            sub = al[y0c - int(Y):y1c - int(Y), x0c - int(X):x1c - int(X)] > 0.5
            under = int((sub & (cm[y0c:y1c, x0c:x1c, 0][:sub.shape[0], :sub.shape[1]] > 0.5)).sum())
            if ex.get('far_body'):                           # v9c: far framing - 0 px on his body / arms / hands
                sb_ = al[y0c - int(Y):y1c - int(Y), x0c - int(X):x1c - int(X)] > 0.10
                mb_ = cm[y0c:y1c, x0c:x1c, 0][:sb_.shape[0], :sb_.shape[1]] > 0.5
                body = 0 if ex.get('map_depth') else int((sb_[:mb_.shape[0], :mb_.shape[1]] & mb_).sum())
                stats.setdefault('exp_body', []).append((round(t, 3), ex['idx'], body))
                if ex.get('map_depth'):                      # pin / pill / credit: never behind him
                    sp = ex.get('map_spots') or {}
                    stats.setdefault('map_hidden', []).append((round(t, 3), ex['idx'], v9c_map_hidden(ex, X, Y, M, cm)))
                fi_ = int(round(t * fpsf))
                if fi_ % 2 == 0:                             # footprint for the final-render re-detection
                    fp = cv2.resize((al > 0.10).astype(np.uint8), (max(1, can.shape[1] // 3), max(1, can.shape[0] // 3)),
                                    interpolation=cv2.INTER_NEAREST) > 0
                    stats.setdefault('exp_fp', {})[fi_] = (X, Y, fp, ex['idx'], bool(ex.get('map_depth')))
    stats['gfx'].append((t, 'explainer', r, ex['name']))
    stats.setdefault('exp', []).append((t, ex['idx'], r, hp))
    stats.setdefault('exp_under', []).append((t, ex['idx'], under))


def v9_events(P):
    ev = []
    for ex in getattr(P, 'exps', []):
        ev += [(q['t'], 'explainer part') for q in ex['parts']]
        ev += [(q['beat'], 'explainer beat') for q in ex['parts'] if q.get('beat')]
        ev += [(x, 'stack item') for q in ex['parts'] for x in q.get('item_t', [])[1:]]
        if 't_verdict' in ex:
            ev.append((ex['t_verdict'], 'verdict'))
        if 't_stamp' in ex:
            ev.append((ex['t_stamp'], 'stamp'))
    for c in getattr(P, 'gfx_cards', []):                    # a card's label pill pops on at his words
        if c.get('label') and c.get('shows') and any(s_['t0'] <= c['label']['t'] < s_['t1'] for s_ in c['shows']):
            ev.append((c['label']['t'], 'card label'))
    for h in getattr(P, 'gfx_heads', []):                     # a header coming back after an explainer
        for a, b in h.get('yields', []):
            if h['t0'] < b < h['t1'] - 0.2:
                ev.append((b, 'header back'))
    return ev


def v9_said_vocab(P):
    vocab = set()
    for k, w in enumerate(P.words):
        c = w['w'].lower()
        vocab.add(_wcore(c))
        for part in re.split(r'[-\s]+', c):
            vocab.add(_wcore(part))
        if k:
            vocab.add(_wcore(P.words[k - 1]['w']) + _wcore(c))
    return vocab


ORDW = dict(first=1, second=2, third=3, fourth=4, fifth=5)


def v9_word_ok(tok, vocab):
    tc = _wcore(tok)
    if not tc or tok in GFX_GLUE or tc in GFX_GLUE or tc in EXP_SCREEN_OK:
        return True
    if tc in vocab or any(len(tc) >= 3 and v.startswith(tc) for v in vocab):
        return True
    numw = {v: k for k, v in NUMW.items()}
    if re.fullmatch(r'\d+', tc):
        n = int(tc)
        return (n in numw and numw[n] in vocab) or any(v.startswith(tc) for v in vocab) or \
            any(ORDW.get(v) == n for v in vocab)
    if tc in ('m²', 'm2', 'sqm'):
        return ('square' in vocab and any(v.startswith(('meter', 'metre')) for v in vocab)) or \
            any(('m2' in v or 'm²' in v) for v in vocab)
    return False


def v9_screen_texts(P):
    """every text the reel puts on screen (besides his own words in the captions and the end card)."""
    out = []
    if P.hb:
        out.append(('hook', P.hb['text']))
    elif P.hook_on and P.hookbox:
        out.append(('hook', P.hookbox['text']))
    ti = getattr(P, 'title', None)
    if ti is not None:
        out.append(('cover title', ti['text']))
    for h in P.gfx_heads:
        out.append(('header', h['headline']))
        if h.get('tip'):
            out.append(('tip badge', str(h['tip'][0])))
    for c in P.gfx_cards:
        if c.get('label'):
            out.append(('card label', c['label']['text']))
        hl = c['item'].get('highlight')
        if isinstance(hl, dict) and hl.get('label'):
            out.append(('plan label', hl['label']))
    for ex in getattr(P, 'exps', []):
        for q in ex['parts']:
            if q.get('text'):
                out.append(('explainer', q['text']))
    for b in P.bigwords:
        out.append(('big word', b['text']))
    if getattr(P, 'nametag', None) is not None:
        out.append(('name tag', 'Umesh Patel North Realty'))
    if any(ex['type'] == 'map' for ex in getattr(P, 'exps', [])):
        out.append(('map', 'OpenStreetMap contributors'))
    for g in P.visuals:
        for c in g['chips']:
            out.append(('icon label', c['label']))
            if c.get('pill'):
                out.append(('icon pill', c['pill']))
    return out


def v9_unsaid(P, texts=None):
    vocab = v9_said_vocab(P)
    bad = []
    for src, txt in (texts if texts is not None else v9_screen_texts(P)):
        for tok in re.split(r'[\s·&+/|,!?:.]+', str(txt).lower()):
            if not v9_word_ok(tok, vocab):
                bad.append((src, tok))
    return bad


def v9_filter_spoken(P):
    """with explainers: no spoken icon / big word while an explainer is up (one thing at a time), and none whose
    words he did not say (icon labels such as 'PRICE' or pills such as 'BUYING COST' are not his words)."""
    busy = exp_busy(P, 0.3)
    vocab = v9_said_vocab(P)
    keep_v, keep_b, dropped = [], [], []
    for g in P.visuals:
        c = g['chips'][0]
        words = ' '.join([c['label']] + ([c['pill']] if c.get('pill') else []))
        if any(g['t0'] < b and g['t1'] > a for a, b in busy):
            dropped.append('icon "%s" (explainer up)' % c['label'])
        elif not all(v9_word_ok(x, vocab) for x in re.split(r'[\s·&+/|,!?:.]+', words.lower())):
            dropped.append('icon "%s" (not his words)' % c['label'])
        else:
            keep_v.append(g)
    for b in P.bigwords:
        if any(b['t0'] < y and b['t1'] > x for x, y in busy):
            dropped.append('big word "%s" (explainer up)' % b['text'])
        elif not all(v9_word_ok(x, vocab) for x in re.split(r'[\s·&+/|,!?:.]+', b['text'].lower())):
            dropped.append('big word "%s" (not his words)' % b['text'])
        else:
            keep_b.append(b)
    P.visuals, P.bigwords = keep_v, keep_b
    if dropped:
        P.exp_log.append('left out for the explainers: ' + '; '.join(dropped))


def v9_sfx(P):
    """each explainer type has its own short sound on its first word (from the existing set); the map's pin pops,
    the sticker pops."""
    out = [(ex['t0'] + 0.02, EXP_SFX[ex['type']], '%s explainer' % ex['type'], -1) for ex in getattr(P, 'exps', [])]
    out += [(ex['t0'] + 1.50, 'pop', 'map pin', -1) for ex in getattr(P, 'exps', []) if ex['type'] == 'map']
    st = getattr(P, 'sticker', None)
    if st is not None:
        out.append((st['t0'] + 0.02, 'pop', 'sticker pop', -1))
    return out


# ---- director output: the resolved storyboard
def v9_storyboard_md(P, rows, path):
    """write the storyboard with output times, the place the layout chose and what the kit did."""
    out = ['| time | his exact words | the idea in plain words | visual type | words on screen | position | '
           'why this helps a viewer | kit result |', '|---|---|---|---|---|---|---|---|']
    results = []
    for r in rows:
        tm, pos, res = '-', r['position'], ''
        if r['type'] in EXP_TYPES:
            ex = next((e for e in getattr(P, 'exps', []) if e['item'].get('start') == r['words'] and
                       e['type'] == r['type']), None)
            if ex is not None:
                tm = '%.2f-%.2fs' % (ex['t0'], ex['t1'])
                pos = '%s, text %d px%s' % (ex['where'], ex['em'], ' (header steps back)' if ex['yield'] else '')
                res = 'shown: ' + ', '.join('"%s" @%.2fs (word %.2fs)' % (q.get('text') or 'items', q['t'], q['t_word'])
                                            for q in ex['parts'])
                ok = True
            else:
                sk = next((why for it, why in getattr(P, 'exp_skipped', []) if it.get('start') == r['words']), None)
                res = 'SKIPPED: ' + (sk or 'not scheduled')
                ok = False
        else:
            ok, tm, res = v9_card_row(P, r)
        results.append((r, ok, res))
        out.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (tm, r['words'], r['idea'], r['type'], r['screen'],
                                                                 pos, r['why'], res))
    open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    P.sb_results = results
    return results


def v9_card_row(P, r):
    """a storyboard row carried by a v8 part (hook / cover title, tip or topic header, photo card, floor plan, end
    card): is it really on screen at his words?"""
    a = _find_from(P, r['words']) if r['words'] and r['type'] != 'end' else None
    t = P.words[a[0]]['so'] if a else None
    te = P.words[a[1]]['eo'] if a else None
    typ = r['type']
    if typ == 'end':
        return True, '%.2fs' % P.speech_end, 'end card (name, phone, logo)'
    if t is None:
        return False, '-', 'SKIPPED: his words not found'
    if typ == 'hook':
        if P.hb or (P.hook_on and P.hookbox):
            return True, '0.00-%.2fs' % P.hook_t1, 'hook on frame 0: "%s"' % (P.hb['text'] if P.hb else P.hookbox['text'])
        ti = getattr(P, 'title', None)
        if ti is not None:
            return True, '0.00-%.2fs' % TITLE_T1, 'cover title on frame 0: "%s"' % ti['text']
        return False, '-', 'SKIPPED: no hook'
    if typ in ('header', 'tip'):
        h = next((h for h in P.gfx_heads if h['t0'] - 1.0 <= t <= h['t1']), None)
        if h is not None and not h.get('hidden'):
            return True, '%.2f-%.2fs' % (h['t0'], h['t1']), 'header "%s"%s' % (h['headline'], (' (tip %d badge)' %
                                                                                         h['tip'][0]) if h.get('tip') else '')
        return False, '-', 'SKIPPED: no header there (headers by judgement)'
    if typ in ('photo', 'plan'):
        imgs = [os.path.basename(p['image']) for p in r.get('parts', []) if p.get('image')]
        if imgs:                                                    # the photos the row names
            cs = [c for c in P.gfx_cards if c['kind'] == typ and os.path.basename(c['image']) in imgs]
        else:
            cs = [c for c in P.gfx_cards if c['kind'] == typ and c['t0'] < te + 0.5 and c['t1'] > t - 0.5]
        shown = [c for c in cs if typ == 'plan' or c.get('shows')]
        if shown:
            return True, '%.2f-%.2fs' % (shown[0]['t0'], shown[-1]['t1']), ', '.join(
                '%s %s' % (typ, os.path.basename(c['image'])) + (' (%s entry, %s)' % (c.get('entry', 'flip'),
                                                                                     c.get('pos', 'lower'))
                                                                 if typ == 'photo' else '') for c in shown)
        return False, '-', 'SKIPPED: card not shown (no room / too short)'
    return False, '-', 'SKIPPED: unknown visual type "%s"' % typ


def v9_checks(P, stats, line, log, sb_path):
    """the v9 checklist lines."""
    fpsf = float(P.fps)
    ck = P.checklist if getattr(P, 'checklist', None) is not None else {}
    rows = getattr(P, 'sb_rows', None) or []
    log('    --- v9 EXPLAINER DIRECTOR ---')
    if rows:
        res = v9_storyboard_md(P, rows, sb_path)
        log('    STORYBOARD (%s):' % os.path.basename(sb_path))
        for ln in open(sb_path, encoding='utf-8').read().splitlines():
            log('      ' + ln)
        miss = [(r['words'], rs) for r, ok, rs in res if not ok]
        seq = [r['type'] for r in rows if r['type'] not in ('end',)]
        same = [(a, i) for i, (a, b) in enumerate(zip(seq[:-1], seq[1:])) if a == b and a in EXP_TYPES + ('photo',)]
        ok1 = not miss and not same
        line(ok1, 'every storyboard idea has an explainer or a card (%d ideas: %d explainers, %d cards - hook / header '
             '/ photo / floor plan / end card); never two of the same visual type in a row%s' % (
                 len(rows), sum(1 for r in rows if r['type'] in EXP_TYPES), sum(1 for r in rows if r['type'] not in
                                                                                 EXP_TYPES),
                 (': SKIPPED ' + '; '.join('"%s" (%s)' % m for m in miss)) if miss else '') +
             (' SAME TYPE IN A ROW: %s' % same if same else ''))
        ck['storyboard'] = (ok1, '%d ideas, skipped: %s' % (len(rows), '; '.join('"%s" (%s)' % m for m in miss) or 'none'))
    else:
        log('    [INFO] no storyboard given')
    exps = getattr(P, 'exps', [])
    for ex in exps:
        log('    [INFO] explainer %s %.2f-%.2fs (%.2fs), %s, text %d px, %s %s/%s, placed %s%s' % (
            ex['name'], ex['t0'], ex['t1'], ex['t1'] - ex['t0'], ex['posture'], ex['em'], ex['var'][0], ex['var'][1],
            ('two-line' if ex['var'][2] else 'one-line') + (', no icons' if len(ex['var']) > 3 else ''), ex['where'], ', header steps back' if ex['yield'] else ''))
    for it, why in getattr(P, 'exp_skipped', []):
        log('    [INFO] explainer not shown: %s "%s" - %s' % (it['type'], it.get('start'), why))
    ems = [ex['em'] for ex in exps]
    er = [(t, i, r, hp) for t, i, r, hp in stats.get('exp', [])]
    zone_bad = []
    for t, i, r, hp in er:
        if r[1] < IG_TOP * H or r[3] > IG_BOTTOM * H + 1 or r[0] < 0 or r[2] > W or \
                (r[2] > IG_RIGHT * W + 1 and r[3] > 0.45 * H and r[1] < 0.85 * H):
            zone_bad.append((round(t, 2), i, [round(v) for v in r]))
    ok2 = (not exps or min(ems) >= EXP_EM_MIN) and not zone_bad
    line(ok2, 'explainer text >= 48 px (%s px); every explainer inside the safe zones (top 8 %%, bottom 15 %%, right 12 %% '
         'at 45-85 %%) in all %d frames%s' % ('/'.join(str(e) for e in ems) or '-', len(er),
                                             (': ' + str(zone_bad[:4])) if zone_bad else ''))
    ck['exp_size_zones'] = (ok2, 'text %s px, %d frames checked' % ('/'.join(str(e) for e in ems) or '-', len(er)))
    caps = {int(round(t * fpsf)): r for t, r in stats.get('cap_draw', [])}
    hdrs = {}
    for t, kind, r, name in stats['gfx']:
        if kind in ('header', 'title'):
            hdrs.setdefault(int(round(t * fpsf)), []).append(r)
    hook_r = P.hb['rect'] if P.hb else (P.hookbox['rect'] if (P.hook_on and P.hookbox) else None)
    face_px, cap_x, hdr_x, hook_x = [], [], [], []
    for t, i, r, hp in er:
        fi = int(round(t * fpsf))
        if hp > 0:
            face_px.append((round(t, 2), i, hp))
        c = caps.get(fi)
        if c is not None and rect_hit(r, c):
            cap_x.append((round(t, 2), i))
        if any(rect_hit(r, h) for h in hdrs.get(fi, [])):
            hdr_x.append((round(t, 2), i))
        if hook_r and t < P.hook_t1 and rect_hit(r, hook_r):
            hook_x.append((round(t, 2), i))
    fv = getattr(P, 'exp_face_final', [])
    ok3 = not (face_px or cap_x or hdr_x or hook_x or fv)
    line(ok3, '0 px overlap between any explainer and his face / head mask, the caption, the header or the hook (%d '
         'frames: mask + face box per frame; final render re-detected %d frames)%s' % (
             len(er), getattr(P, 'exp_face_final_n', 0),
             ': face %s caption %s header %s hook %s final %s' % (face_px[:3], cap_x[:3], hdr_x[:3], hook_x[:3], fv[:3])
             if not ok3 else ''))
    ck['exp_overlap'] = (ok3, '0 px vs face/head mask, caption, header, hook in %d frames' % len(er))
    lag, dur = [], []
    first_seen = {}
    for t, i, r, hp in er:
        first_seen.setdefault(i, t)
    for ex in exps:
        for q in ex['parts']:
            d = q['t'] - q['t_word']
            if d > EXP_PART_LAG + 1e-6 or d < -0.15:
                lag.append((ex['name'], q.get('text'), round(d, 2)))
        D = ex['t1'] - ex['t0']
        if not (EXP_D_MIN - 1e-6 <= D <= EXP_D_MAX + 1e-6):
            dur.append((ex['name'], round(D, 2)))
        fs = first_seen.get(ex['idx'])
        if fs is None or fs - ex['parts'][0]['t_word'] > EXP_PART_LAG + 1e-6:
            lag.append((ex['name'], 'first frame', fs))
    ok4 = not lag and not dur
    line(ok4, 'each explainer part appears within 0.3 s of its word (worst %+.2fs); each explainer 2.0-4.5 s (%s)%s' % (
        max([q['t'] - q['t_word'] for ex in exps for q in ex['parts']] or [0]),
        ', '.join('%.1f' % (ex['t1'] - ex['t0']) for ex in exps) or '-', (': ' + str((lag + dur)[:4])) if not ok4 else ''))
    ck['exp_timing'] = (ok4, 'parts on their words, durations %s s' % ', '.join('%.1f' % (ex['t1'] - ex['t0']) for ex in exps))
    ev = sorted(set(round(t, 3) for t, _ in pace_events(P, True) if 0 <= t <= P.speech_end))
    ev = sorted(set(ev + [0.0, round(P.speech_end, 3)]))
    gaps = [(round(b - a, 2), a, b) for a, b in zip(ev[:-1], ev[1:])]
    mg = max(gaps) if gaps else (0, 0, 0)
    ok5 = mg[0] <= PACE_MAX + 0.05
    line(ok5, 'longest stretch with nothing new on screen %.2fs (%.2f-%.2fs) <= 2.5 s, whole reel up to the end card '
         '(explainers + their parts, cards, headers, big words, icons, framing changes)' % mg)
    ck['pace_new'] = (ok5, 'longest %.2fs at %.2f-%.2fs' % mg)
    bad = v9_unsaid(P)
    ok6 = not bad
    line(ok6, 'no on-screen word he did not say (hook, headers, tip badges, card labels, explainers, big words, icons; '
         'end card: only "North Realty", "Umesh" and the phone number)%s' % (
             (': ' + ', '.join('%s "%s"' % b for b in bad[:8])) if bad else ''))
    ck['screen_words'] = (ok6, '%d on-screen texts checked against his transcript' % len(v9_screen_texts(P)))
    P.checklist = ck


def v9_pace_fill(P):
    """after the v7 pace step: a stretch > 2.5 s that an explainer leaves gets a framing change right as it goes
    (or at a word start), never in the hook / cover title, under a card or an explainer."""
    if not getattr(P, 'exp_on', False) or not P.opt.pace or not P.words or P.ctype == 'WALKTHROUGH':
        return []
    lv = levels_of(P)
    fpsf = float(P.fps)
    hook_end = max((P.hook_t1 + HOOK_EASE / fpsf + 0.2) if P.hook_on else 1.6,
                   (TITLE_T1 + 0.1) if getattr(P, 'title_text', None) else 0)
    busy = [(c['t0'] - 0.3, c['t1'] + 0.3) for c in getattr(P, 'gfx_cards', [])] + exp_busy(P, 0.02) + \
           [(b['t0'] - 0.15, b['t1'] + 0.15) for b in P.bigwords] + [(g['t0'] - 0.15, g['t1'] + 0.15) for g in P.visuals]
    added = []
    for _ in range(20):
        gaps, end = pace_gaps(P)
        gaps = [g for g in gaps if g[0] > PACE_MAX - 0.05]
        if not gaps:
            break
        done = False
        for g, a, b in sorted(gaps, reverse=True):
            opts = [ex['t1'] + 0.04 for ex in getattr(P, 'exps', []) if a + 0.5 < ex['t1'] + 0.04 < b - 0.5]
            opts += [w['so'] - 0.03 for w in P.words if a + 0.6 < w['so'] - 0.03 < b - 0.6]
            opts = [c for c in opts if c > hook_end and not any(x0 <= c <= x1 for x0, x1 in busy)
                    and max(c - a, b - c) <= PACE_MAX - 0.05 + max(0.0, g - 2 * (PACE_MAX - 0.05))]
            for c in sorted(opts, key=lambda c: abs(c - (a + b) / 2.0)):
                k = next((i for i, z in enumerate(P.zones) if z['t0'] + 0.3 < c < z['t1'] - 0.3), None)
                if k is None:
                    continue
                z = P.zones[k]
                nxt = P.zones[k + 1]['z'] if k + 1 < len(P.zones) else None
                choice = [(nm, lv[nm]) for nm in ('TIGHT', 'WIDE', 'FIRST')
                          if abs(lv[nm] - z['z']) > 0.03 and (nxt is None or abs(lv[nm] - nxt) > 0.03)]
                if not choice:
                    continue
                nm, zz = choice[0]
                P.zones.insert(k + 1, dict(z, t0=c, level='PACE' if nm == 'FIRST' else nm, z=zz))
                z['t1'] = c
                added.append((round(c, 2), round(zz * 100)))
                done = True
                break
            if done:
                break
        if not done:
            break
    if added:
        refresh_crops(P)
        P.pace_added = (getattr(P, 'pace_added', None) or []) + added
    return added


def exp_sizes(em, rule):
    """v9c MEDIUM sizes from the text size: icons, stack tiles, stamps (far / selfie rules)."""
    if rule == 'far':
        lo, hi = EXP_FAR_ICON
        ic = int(clamp(1.55 * em, lo, hi))
        return dict(em=em, icon=ic, tile=ic, vstamp=int(clamp(1.15 * em, 64, 96)), xstamp=int(clamp(1.45 * em, 84, 120)),
                    chart_h=220, disc=ic)
    lo, hi = EXP_SELFIE_ICON
    ic = int(clamp(1.45 * em, lo, hi))
    return dict(em=em, icon=ic, tile=ic, vstamp=int(clamp(1.15 * em, 56, 84)), xstamp=int(clamp(1.4 * em, 70, 100)),
                chart_h=160, disc=ic)


def exp_wrange(ex, rule):
    """v9c: the allowed width (fraction of the frame) of an explainer for its type and size rule."""
    if ex['type'] == 'map':
        return EXP_MAP_W
    if ex['type'] == 'tip':
        return EXP_TIP_W
    return EXP_FAR_W if rule == 'far' else EXP_SELFIE_W


def exp_erange(ex, rule):
    """v9c: (hard min, preferred min, max) text size for its type and size rule."""
    if ex['type'] == 'tip':
        return EXP_TIP_EM[0], EXP_TIP_EM[0], EXP_TIP_EM[1]
    if rule == 'far':
        return EXP_FAR_EM[0], EXP_FAR_EM_PREF, EXP_FAR_EM[1]
    return EXP_SELFIE_EM[0], EXP_SELFIE_EM_PREF, EXP_SELFIE_EM[1]


def exp_lines(text, em, nmax):
    """<= nmax lines, split between words (or after a hyphen); the narrowest split, fewer lines on a tie."""
    t = text.upper().strip()
    f = font('blk', em)
    toks = []
    for w in t.split(' '):
        if '-' in w.strip('-') and len(w) > 9:
            a, b = w.split('-', 1)
            toks += [a + '-', '\u0000' + b]
        else:
            toks.append(w)
    best = None
    n = len(toks)
    import itertools
    for k in range(0, min(nmax, n) ):
        for cuts in itertools.combinations(range(1, n), k):
            ls, a = [], 0
            for c in list(cuts) + [n]:
                ls.append(' '.join(toks[a:c]).replace(' \u0000', '').replace('\u0000', ''))
                a = c
            wmax = max(f.getlength(x) for x in ls)
            key = (round(wmax), len(ls))
            if best is None or key < best[0]:
                best = (key, ls)
    return best[1] if best else [t]


def map_assets():
    """the OpenStreetMap image + suburb positions from the kit's assets/ folder (never downloaded at run time)."""
    if 'img' not in _MAP:
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
        jp = os.path.join(base, 'darwin_map.json')
        if not os.path.exists(jp):
            _MAP['img'] = None
            return _MAP
        js = json.load(open(jp))
        im = cv2.imread(os.path.join(base, js['image']))
        if im is not None:                                   # light brand tint: a little desaturated, warm
            g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)[..., None].astype(np.float32)
            f = im.astype(np.float32) * 0.72 + g * 0.28
            f = f * 0.92 + np.array(WARM[::-1], np.float32) * 0.08
            im = np.clip(f, 0, 255).astype(np.uint8)
        _MAP.update(img=im, js=js, sub=js['suburbs'], attr=js.get('attribution', '© OpenStreetMap contributors'))
        pts = np.array([v['px'] for v in js['suburbs'].values()], np.float32)
        _MAP['all'] = (float(pts[:, 0].min()), float(pts[:, 1].min()), float(pts[:, 0].max()), float(pts[:, 1].max()))
    return _MAP


def _map_window(cx, cy, ww, ar, img):
    hh = ww / ar
    H_, W_ = img.shape[:2]
    ww, hh = min(ww, W_), min(hh, H_)
    x0 = clamp(cx - ww / 2.0, 0, W_ - ww)
    y0 = clamp(cy - hh / 2.0, 0, H_ - hh)
    return x0, y0, ww, hh


def _attr_sprite(px):
    if px not in _ATTR:
        txt = map_assets().get('attr', '© OpenStreetMap contributors')
        f = font('sb', px)
        tw_ = int(f.getlength(txt)) + 20
        im = Image.new('RGBA', (tw_, px + 14), (255, 255, 255, 215))
        ImageDraw.Draw(im).text((10, (px + 14) / 2.0), txt, font=f, fill=NAVY + (255,), anchor='lm')
        _ATTR[px] = pil_to_pm(im)
    return _ATTR[px]


def draw_map_card(P, can, e, ex, t, M, fpsf):
    """rounded map card: the whole Darwin-Palmerston area, a 1.2 s eased zoom into the suburb, the pin drops with a
    bounce + ripple, the suburb name as he says it, (c) OpenStreetMap contributors bottom-right."""
    A = map_assets()
    img = A.get('img')
    if img is None:
        return
    cw, ch = e['cw'], e['ch']
    q = ex['parts'][0]
    sub = A['sub'].get(q.get('suburb') or q.get('text', '').title())
    if sub is None:
        return
    ar = cw / float(ch)
    a0 = A['all']
    allw = max(a0[2] - a0[0] + 260, (a0[3] - a0[1] + 260) * ar)
    w0 = (a0[0] + a0[2]) / 2.0, (a0[1] + a0[3]) / 2.0, allw
    sp = ex.get('map_spots') or dict(lab='bl', attr='br', pin=(0.5, 0.5), lab_em=_map_label_em(e), R=34)
    ww1 = max(380.0, 300.0 * ar)
    fx, fy = sp['pin']                                       # v9c: the suburb lands where the pin is clearly seen
    w1 = sub['px'][0] + (0.5 - fx) * ww1, sub['px'][1] + (0.5 - fy) * ww1 / ar, ww1
    tz0 = ex['t0'] + 0.25
    u = ease_io(clamp((t - tz0) / 1.2, 0, 1))
    cx_ = w0[0] + (w1[0] - w0[0]) * u
    cy_ = w0[1] + (w1[1] - w0[1]) * u
    ww = math.exp(math.log(w0[2]) + (math.log(w1[2]) - math.log(w0[2])) * u)
    x0, y0, ww, hh = _map_window(cx_, cy_, ww, ar, img)
    crop = img[int(y0):int(y0 + hh), int(x0):int(x0 + ww)]
    view = cv2.resize(crop, (cw, ch), interpolation=cv2.INTER_AREA).astype(np.float32)
    k = (t - ex['t0']) * fpsf
    s, a = _pop(k)
    rr, ring, sh_, glow, pad = _card_masks(cw, ch)
    card = np.zeros((ch + 2 * pad, cw + 2 * pad, 4), np.float32)
    card[..., 3] = sh_ * 0.9
    reg = card[pad:pad + ch, pad:pad + cw]
    og = np.array(WHITE, np.float32)
    rr3, ring3 = rr[..., None], ring[..., None]
    col = view * (1 - ring3) + og * ring3
    reg[..., :3] = col * rr3 + reg[..., :3] * (1 - rr3)
    reg[..., 3:] = rr3 + reg[..., 3:] * (1 - rr3)
    # pin: drops after the zoom, bounce + ripple
    tp = tz0 + 1.25
    px_ = pad + (sub['px'][0] - x0) / ww * cw
    py_ = pad + (sub['px'][1] - y0) / hh * ch
    ov = np.zeros(card.shape[:2] + (4,), np.uint8)
    em = sp['lab_em']                                        # the name pill fits the card and leaves the pin free
    if t >= tp:
        qd = (t - tp) * fpsf
        drop = -90 * (1 - ease_out_back(clamp(qd / 9.0, 0, 1), 2.2))
        for j in range(2):                                   # ripple
            rq = (t - tp - 0.22 - 0.28 * j)
            if 0 < rq < 0.9:
                rad = int(18 + 110 * ease_out(rq / 0.9))
                al = int(220 * (1 - rq / 0.9))
                cv2.circle(ov, (int(px_), int(py_)), rad, (ORANGE[2], ORANGE[1], ORANGE[0], al), 5, cv2.LINE_AA)
        R = sp['R']
        yy = py_ + drop
        cv2.circle(ov, (int(px_), int(yy - 1.7 * R)), R + 5, (255, 255, 255, 255), -1, cv2.LINE_AA)
        tri = np.int32([[px_ - R * 0.85, yy - 1.4 * R], [px_ + R * 0.85, yy - 1.4 * R], [px_, yy]])
        cv2.fillPoly(ov, [tri + np.int32([[0, -2], [0, -2], [0, 4]])], (255, 255, 255, 255), cv2.LINE_AA)
        cv2.circle(ov, (int(px_), int(yy - 1.7 * R)), R, (ORANGE[2], ORANGE[1], ORANGE[0], 255), -1, cv2.LINE_AA)
        cv2.fillPoly(ov, [tri], (ORANGE[2], ORANGE[1], ORANGE[0], 255), cv2.LINE_AA)
        cv2.circle(ov, (int(px_), int(yy - 1.7 * R)), int(R * 0.42), (255, 255, 255, 255), -1, cv2.LINE_AA)
    pm = _ov_to_pm(ov)
    card = pm + card * (1 - pm[..., 3:4])
    if t >= tp + 0.15 and q.get('text'):                     # the suburb name as he says it
        lab = exp_panel(dict(text=q['text'], icon='map-pin'), em, 'row', 1, icon_px=int(0.9 * em), bg=True)
        sp_, inf = lab
        ls, la = _pop((t - tp - 0.15) * fpsf)
        mg = 0.04 * cw
        lx = pad + (mg + inf['pw'] / 2.0 if sp['lab'][1] == 'l' else cw - mg - inf['pw'] / 2.0)
        ly = pad + (0.06 * ch + inf['ph'] / 2.0 if sp['lab'][0] == 't' else ch - 0.06 * ch - inf['ph'] / 2.0)
        _pm_scaled(card, sp_, lx, ly, ls, la)
    at = _attr_sprite(22)
    ax = pad + (14 if sp['attr'][1] == 'l' else cw - at.shape[1] - 14)
    ay = pad + (12 if sp['attr'][0] == 't' else ch - at.shape[0] - 12)
    _pm_over(card, at, ax, ay)
    if ex.get('map_depth'):                                  # v9c: tucked behind him - never grows past its box
        s = min(s, 1.0)
    _pm_scaled(can, card, e['cx'] + M, e['cy'] + M, s * ex.get('_breath', 1.0), a)


def _map_label_em(e, text=''):
    em = int(clamp(min(e['em'], 0.20 * e['ch'], 68), 40, 68))
    while text and em > 40 and exp_panel(dict(text=text, icon='map-pin'), em, 'row', 1, icon_px=int(0.9 * em),
                                         bg=True)[1]['pw'] > 0.62 * e['cw']:
        em -= 2                                              # v9c: the pill fits the card, the pin stays free
    return em


def v9c_map_spots(ex, Bb, gm, x, y, depth):
    """v9c: where the pin, the suburb pill and the (c) OpenStreetMap credit go on the map card - only where nothing
    of him covers the card (his hair may tuck over its lower edge), all clearly visible at 360x640."""
    e = next(e for e in gm['elems'] if e['kind'] == 'map')
    cw, ch = e['cw'], e['ch']
    X0, Y0 = x + e['cx'] - cw / 2.0, y + e['cy'] - ch / 2.0
    occ = np.zeros((ch, cw), bool)
    if depth:                                                 # his person mask (union over the frames) on the card
        g = EXP_GRID
        sub = Bb[int(max(0, Y0 // g)):int(math.ceil((Y0 + ch) / g)), int(max(0, X0 // g)):int(math.ceil((X0 + cw) / g))]
        if sub.size:
            big = cv2.resize(sub.astype(np.uint8), (sub.shape[1] * g, sub.shape[0] * g), interpolation=cv2.INTER_NEAREST) > 0
            ox, oy = int(X0 - (X0 // g) * g), int(Y0 - (Y0 // g) * g)
            big = big[oy:oy + ch, ox:ox + cw]
            occ[:big.shape[0], :big.shape[1]] = big
    txt = ex['parts'][0].get('text', '')
    em = _map_label_em(e, txt)
    inf_ = exp_panel(dict(text=txt, icon='map-pin'), em, 'row', 1, icon_px=int(0.9 * em), bg=True)[1]
    lw, lh = int(inf_['pw']), int(inf_['ph'])
    mg = int(0.04 * cw)

    def rect(corner, w_, h_):
        x0 = mg if corner[1] == 'l' else cw - mg - w_
        y0 = int(0.06 * ch) if corner[0] == 't' else ch - int(0.06 * ch) - h_
        return (x0, y0, x0 + w_, y0 + h_)

    def clear(r, pad=8):
        x0, y0, x1, y1 = [int(v) for v in (r[0] - pad, r[1] - pad, r[2] + pad, r[3] + pad)]
        return not occ[max(0, y0):max(0, y1), max(0, x0):max(0, x1)].any()
    order = ['tl', 'tr', 'bl', 'br'] if depth else ['bl', 'tl', 'br', 'tr']
    lab = next((c for c in order if clear(rect(c, lw, lh))), order[0])
    aw, ah = 330, 38
    attr = next((c for c in ['br', 'bl', 'tr', 'tl'] if c != lab and clear(rect(c, aw, ah), 4)),
                'tr' if lab != 'tr' else 'tl')
    lr, ar_ = rect(lab, lw, lh), rect(attr, aw, ah)
    R = max(34, int(0.5 * em))
    best = None
    for fy in ((0.62, 0.56, 0.68, 0.50) if lab[0] == 't' else (0.42, 0.36, 0.48, 0.30, 0.55)):
        for fx in (0.5, 0.42, 0.58, 0.34, 0.66, 0.26, 0.74):
            px, py = fx * cw, fy * ch
            pr = (px - 1.3 * R, py - 3.2 * R, px + 1.3 * R, py + 0.5 * R)
            ok = clear(pr, 10) and not rect_hit(pr, lr) and not rect_hit(pr, ar_) and pr[1] > 0
            if ok:
                best = (fx, fy)
                break
        if best:
            break
    ex['map_spots'] = dict(lab=lab, attr=attr, pin=best or (0.5, 0.42), lab_em=em, R=R, lab_wh=(lw, lh),
                           occ_px=int(occ.sum()))


def v9c_map_hidden(ex, X, Y, M, cm):
    """px of his person mask over the map pin, the suburb pill and the credit (must be 0)."""
    sp = ex.get('map_spots')
    if not sp:
        return 0
    e = next(e for e in ex['geom']['elems'] if e['kind'] == 'map')
    cw, ch = e['cw'], e['ch']
    cx0, cy0 = X + e['cx'] + M - cw / 2.0, Y + e['cy'] + M - ch / 2.0
    em, R = sp['lab_em'], sp['R']
    lw, lh_ = sp.get('lab_wh', (0.62 * cw, 1.45 * em))
    rs = []
    px, py = sp['pin'][0] * cw, sp['pin'][1] * ch
    rs.append((px - 1.1 * R, py - 2.8 * R, px + 1.1 * R, py))
    mg = 0.04 * cw
    lx0 = mg if sp['lab'][1] == 'l' else cw - mg - lw
    ly0 = 0.06 * ch if sp['lab'][0] == 't' else ch - 0.06 * ch - 1.45 * em
    rs.append((lx0, ly0, lx0 + lw, ly0 + 1.45 * em))
    ax0 = 14 if sp['attr'][1] == 'l' else cw - 330 - 14
    ay0 = 12 if sp['attr'][0] == 't' else ch - 36 - 12
    rs.append((ax0, ay0, ax0 + 330, ay0 + 36))
    n = 0
    for r in rs:
        x0, y0 = int(max(0, cx0 + r[0])), int(max(0, cy0 + r[1]))
        x1, y1 = int(min(W, cx0 + r[2])), int(min(H, cy0 + r[3]))
        if x1 > x0 and y1 > y0:
            n += int((cm[y0:y1, x0:x1, 0] > 0.5).sum())
    return n


_SEGF = {}


def v9c_final_body(P, fr, fpd, t):
    """v9c: his person mask detected again on the FINAL frame (360x640) vs the explainer's footprint -> px (full res)."""
    if 'seg' not in _SEGF:
        _SEGF['seg'] = Segmenter()
    seg = _SEGF['seg']
    if not seg.ok:
        return None
    seg.reset()
    m = seg(cv2.resize(fr, (360, 640), interpolation=cv2.INTER_AREA)) > 0.5
    X, Y, fp, idx, dep = fpd
    x0, y0 = int(round(X / 3.0)), int(round(Y / 3.0))
    a0, b0 = max(0, -x0), max(0, -y0)
    x1, y1 = min(360, x0 + fp.shape[1]), min(640, y0 + fp.shape[0])
    if x1 <= max(0, x0) or y1 <= max(0, y0):
        return 0
    sub = fp[b0:b0 + (y1 - max(0, y0)), a0:a0 + (x1 - max(0, x0))]
    return int((sub & m[max(0, y0):y1, max(0, x0):x1][:sub.shape[0], :sub.shape[1]]).sum()) * 9


def _scale_canvas(can, s):
    h, w = can.shape[:2]
    Mx = cv2.getRotationMatrix2D((w / 2.0, h / 2.0), 0, s)
    return cv2.warpAffine(can, Mx, (w, h), flags=cv2.INTER_LINEAR, borderValue=0)


def _depth_board(w, h):
    """a warm rounded board with a thin orange edge - it sits behind him (the depth effect)."""
    key = (w // 4, h // 4)
    if key not in _BOARD:
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([6, 6, w - 7, h - 7], 34, fill=WARM + (238,), outline=ORANGE + (255,), width=6)
        _BOARD[key] = pil_to_pm(im)
        if len(_BOARD) > 20:
            _BOARD.pop(next(iter(_BOARD)))
    b = _BOARD[key]
    if b.shape[:2] != (h, w):
        b = cv2.resize(b, (w, h), interpolation=cv2.INTER_LINEAR)
    return b


def _free_rect(B, r):
    """the free rectangle around box r in the blocked grid B (greedy grow left/right, then up/down)."""
    g = EXP_GRID
    gh, gw = B.shape
    x0, y0 = int(max(0, r[0] // g)), int(max(0, r[1] // g))
    x1, y1 = int(min(gw, math.ceil(r[2] / g))), int(min(gh, math.ceil(r[3] / g)))
    while x0 > 0 and not B[y0:y1, x0 - 1].any():
        x0 -= 1
    while x1 < gw and not B[y0:y1, x1].any():
        x1 += 1
    while y0 > 0 and not B[y0 - 1, x0:x1].any():
        y0 -= 1
    while y1 < gh and not B[y1, x0:x1].any():
        y1 += 1
    return (x0 * g, y0 * g, x1 * g, y1 * g)


def v9b_pick_depth(P, masks):
    """DEPTH: on 1-2 hero explainers per reel (far / standing framing only, never selfie) a soft board behind the
    explainer tucks BEHIND his head / shoulders (person mask in front). Only the board goes behind him - every
    word, icon and tick stays in the free area (0 px of text under the mask)."""
    if getattr(P, 'face_h', 0) >= SELFIE_FACE_H:
        return
    fpsf = float(P.fps)
    cands = []
    for ex in P.exps:
        if ex.get('rule') != 'far' or not ex['place'].startswith('free') or ex['type'] == 'map':
            continue
        fs = [face_any(P, (ex['t0'] + ex['t1']) / 2.0)]
        f = fs[0]
        if f is None:
            continue
        ht = head_top(f)
        x, y = ex['xy']
        gm = ex['geom']
        if y + gm['h'] > ht + 10 or ht - (y + gm['h']) > 260:   # sits right above his head
            continue
        mx = float(np.abs(ex['follow'][:, 0]).max()) if len(ex['follow']) else 0
        bx0, bx1 = x - 28 - mx, x + gm['w'] + 28 + mx
        by0 = max(IG_TOP * H + 10, y - 26)
        by1 = min(max(y + gm['h'] + 40, f[1] + 0.20 * (f[3] - f[1])), CAP_MIN_Y - 40)   # behind the top of his head
        caps = [c['box_rect'] for c in P.caps if c['t0'] < ex['t1'] and c['t1'] > ex['t0']]
        for c in caps:
            by1 = min(by1, c[1] - 24)
        if bx1 - bx0 < 200 or by1 - by0 < gm['h'] + 50 or by1 < head_top(f) + 20:
            continue
        bx0, bx1 = max(0.035 * W, bx0), min(IG_RIGHT * W - 8 if by1 > 0.45 * H else 0.965 * W, bx1)
        cands.append((gm['w'] * gm['h'], ex, (bx0, by0, bx1, by1)))
    for _, ex, r in sorted(cands, key=lambda c: -c[0])[:2]:
        ex['depth'] = r
        ex['where'] += ' (depth: its board tucks behind his head)'


def v9b_plan_person_fx(P):
    """STICKER POP (once: on the hook, not in a selfie close-up), NAME TAG (1-3 s after the hook), HAND POINTER
    (only with a hand / pose model in the installed package - else skipped)."""
    fpsf = float(P.fps)
    P.sticker, P.nametag, P.pointer_note = None, None, ''
    selfie = getattr(P, 'face_h', 0) >= SELFIE_FACE_H
    hook_end = P.hook_t1 if (P.hook_on and P.hb) else (TITLE_T1 if getattr(P, 'title', None) is not None else
                                                       (P.hook_t1 if P.hook_on else 0.0))
    if not selfie and P.words:
        t0 = 1.05 if hook_end >= 2.0 else hook_end + 0.3          # pop sound >= 1 s after the hook riser
        P.sticker = dict(t0=t0, t1=t0 + STICKER_D, where='on the hook (%.1f-%.1fs)' % (t0, t0 + STICKER_D))
    # name tag: "Umesh Patel · North Realty" pill, after the hook (never on frame 0), about 2.5 s
    t0 = hook_end + 0.25
    nxt = min([c['t0'] for c in P.gfx_cards if c['t0'] > t0 - 0.2] + [P.speech_end])
    t1 = min(t0 + 2.5, nxt - 0.1)
    if t1 - t0 >= 1.5:
        P.nametag = dict(t0=t0, t1=t1)
    hand_model = find_model('hand_landmarker.task') or find_model('pose_landmarker_lite.task')
    P.pointer_note = ('hand model %s found' % hand_model) if hand_model else \
        'hand pointer skipped: the installed mediapipe has no hand / pose landmark model (no downloads allowed)'


def nametag_sprite(small=False):
    key = 'spr_s' if small else 'spr'
    if key not in _TAG:
        _TAG.pop('spr', None) if False else None
        em = 38 if small else 46
        fl = font('blk', em)
        a, b = 'UMESH PATEL', 'NORTH REALTY'
        wa, wb = fl.getlength(a) + 56, fl.getlength(b) + 56
        h = 76 if small else 92
        M = 20
        im = Image.new('RGBA', (int(wa + wb) + 2 * M, h + 2 * M), (0, 0, 0, 0))
        m = Image.new('L', im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([M, M, M + wa + wb, M + h], h // 2, fill=255)
        im = Image.alpha_composite(im, _soft_shadow(m, 10, 0.45, 6))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([M, M, M + wa + wb, M + h], h // 2 - 1, fill=ORANGE + (255,))
        d.rounded_rectangle([M, M, M + wa, M + h], h // 2 - 1, fill=BLUE + (255,), corners=(True, False, False, True))
        d.rectangle([M + wa, M, M + wa + 4, M + h], fill=WHITE + (255,))
        d.text((M + wa / 2.0, M + h / 2.0 + 2), a, font=fl, fill=WHITE + (255,), anchor='mm')
        d.text((M + wa + wb / 2.0, M + h / 2.0 + 2), b, font=fl, fill=WHITE + (255,), anchor='mm')
        _TAG[key] = pil_to_pm(im)
        _TAG['M'] = M
    return _TAG[key], _TAG['M']


def v9b_layout_nametag(P):
    """place the name tag beside / below his shoulder: never on his face, a caption, an explainer or a card."""
    nt = P.nametag
    if nt is None:
        return
    nt['small'] = getattr(P, 'face_h', 0) >= SELFIE_FACE_H
    spr, M = nametag_sprite(nt['small'])
    w, h = spr.shape[1], spr.shape[0]
    fpsf = float(P.fps)
    gh, gw = H // EXP_GRID, W // EXP_GRID
    B = np.zeros((gh, gw), bool)
    B[:int((IG_TOP * H + 8) / EXP_GRID), :] = True
    B[int((IG_BOTTOM * H - 8) / EXP_GRID):, :] = True
    B[:, :int(0.035 * W / EXP_GRID)] = True
    B[:, int(0.965 * W / EXP_GRID):] = True
    B[int(0.45 * H / EXP_GRID) - 2:, int((IG_RIGHT * W - 6) / EXP_GRID):] = True
    fs = []
    t = nt['t0']
    while t < nt['t1']:
        f = face_any(P, t)
        if f is not None:
            _grid_rect(B, _head_rect(f, 30))
            fs.append(f)
        t += 2.0 / fpsf
    B0 = B.copy()
    for c in P.caps:
        if c['t0'] < nt['t1'] and c['t1'] > nt['t0']:
            r = c['box_rect']
            _grid_rect(B, (r[0] - 20, r[1] - 20, r[2] + 20, r[3] + 20))
    for ex in P.exps:
        if ex['t0'] < nt['t1'] + 0.1 and ex['t1'] > nt['t0'] - 0.1:
            r = ex['rect']
            _grid_rect(B, (r[0] - 70, r[1] - 70, r[2] + 70, r[3] + 70))
            if ex.get('depth'):
                _grid_rect(B, ex['depth'])
    for h_ in P.gfx_heads:
        if h_['t0'] < nt['t1'] and h_['t1'] > nt['t0']:
            _grid_rect(B, _grow(h_['rect'], 20))
    ti = getattr(P, 'title', None)
    if ti is not None and nt['t0'] < TITLE_T1 + 0.3:
        _grid_rect(B, _grow(ti['rect'], 20))
    if P.hb and nt['t0'] < P.hook_t1 + 0.3:
        _grid_rect(B, _grow(P.hb['rect'], 20))
    wc, hc = int(math.ceil(w / EXP_GRID)), int(math.ceil(h / EXP_GRID))
    pos = _fits(B, wc, hc)
    capw = [c for c in P.caps if c['t0'] < nt['t1'] and c['t1'] > nt['t0']]
    moved = False
    if nt['small'] and capw:                                 # selfie: below his chin, the caption just below
        pos = np.zeros((0, 2), int)
    if not len(pos) and capw:                                # the caption moves just below the tag
        B2 = B0.copy()
        one = {}
        for c in capw:                                       # the moved caption on one row (>= 60 px) if it fits
            e_ = c['em']
            while e_ > 60 and cap_row_w(P, c['words'], e_) > CAP_MAXW - 52:
                e_ -= 2
            if cap_row_w(P, c['words'], e_) <= CAP_MAXW - 52:
                one[id(c)] = (e_, cap_h('blk', e_) + 0.22 * e_ + 32)
        caph = max(one[id(c)][1] if id(c) in one else c['box_rect'][3] - c['box_rect'][1] for c in capw)
        _grid_rect(B2, (0, CAP_MAX_Y - caph - 16, W, H))
        pos = _fits(B2, wc, hc)
        moved = bool(len(pos))
    if not len(pos):
        P.nametag = None
        return
    fm = np.median(np.array(fs), axis=0) if fs else (W * 0.4, H * 0.3, W * 0.6, H * 0.45)
    ty = fm[3] + 0.55 * (fm[3] - fm[1])                       # shoulder line
    tx = 0.44 * W
    cx = pos[:, 0] * EXP_GRID + w / 2.0
    cy = pos[:, 1] * EXP_GRID + h / 2.0
    k = int(np.argmin(np.abs(cy - ty) + 0.35 * np.abs(cx - tx)))
    nt['xy'] = (float(pos[k][0] * EXP_GRID), float(pos[k][1] * EXP_GRID))
    nt['rect'] = (nt['xy'][0] + M, nt['xy'][1] + M, nt['xy'][0] + w - M, nt['xy'][1] + h - M)
    if moved:
        for c in capw:
            if id(c) in one and len(c.get('rows') or [1]) > 1:
                e_, hb_ = one[id(c)]
                c['em'], c['rows'] = e_, [list(c['words'])]
                c['w'] = cap_row_w(P, c['words'], e_)
                c.pop('kc', None)
                P.capcache = {}
                top = min(nt['rect'][3] + 20, CAP_MAX_Y - hb_)
                c['box_rect'] = (CAP_CX - c['w'] / 2 - 26, top, CAP_CX + c['w'] / 2 + 26, top + hb_)
                c['cy'] = top + hb_ / 2.0
                c.pop('_strip', None)
                P.cap_moved = getattr(P, 'cap_moved', []) + [(c['t0'], c['t1'])]
                continue
            hb_ = c['box_rect'][3] - c['box_rect'][1]
            top = min(nt['rect'][3] + 20, CAP_MAX_Y - hb_)
            dy_ = top - c['box_rect'][1]
            if dy_ > 0:
                r = c['box_rect']
                c['box_rect'] = (r[0], r[1] + dy_, r[2], r[3] + dy_)
                c['cy'] += dy_
                c.pop('_strip', None)
                P.cap_moved = getattr(P, 'cap_moved', []) + [(c['t0'], c['t1'])]


def v9b_draw_nametag(P, img, t, bl, stats):
    nt = getattr(P, 'nametag', None)
    if nt is None or 'xy' not in nt or not (nt['t0'] <= t < nt['t1']):
        return
    fpsf = float(P.fps)
    spr, M = nametag_sprite(nt.get('small', False))
    k = (t - nt['t0']) * fpsf
    s, a = _pop(k)
    dx = -60 * (1 - ease_out(clamp(k / 8.0, 0, 1)))           # slide + pop
    a *= clamp((nt['t1'] - t) * fpsf / EXP_OUT_F, 0, 1)
    bl.blit_scaled(img, spr, nt['xy'][0] + spr.shape[1] / 2.0 + dx, nt['xy'][1] + spr.shape[0] / 2.0, s, a, 'nametag')
    if a > 0.05:
        r = nt['rect']
        stats['gfx'].append((t, 'nametag', (r[0] + dx, r[1], r[2] + dx, r[3]), 'name tag'))


def v9b_sticker(P, img, t, m, stats):
    """STICKER POP: a clean white outline (9 px, from his person mask) + soft shadow around him, with a small
    100 -> 103 -> 100 % pop, held 0.6 s. Live video (no freeze-frame), so his lips stay in sync."""
    st = getattr(P, 'sticker', None)
    if st is None or m is None or not (st['t0'] <= t < st['t1']):
        return img
    fpsf = float(P.fps)
    u = (t - st['t0']) / STICKER_D
    a = min(1.0, (t - st['t0']) * fpsf / 3.0) * min(1.0, (st['t1'] - t) * fpsf / 3.0)
    mm = m[..., 0] if m.ndim == 3 else m
    body = (mm > 0.5).astype(np.uint8)
    k9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))
    dil = cv2.dilate(body, k9)
    ring = cv2.GaussianBlur(((dil > 0) & (body == 0)).astype(np.float32), (0, 0), 1.1)
    ring[:3, :] = ring[-3:, :] = 0
    ring[:, :3] = ring[:, -3:] = 0
    sh = cv2.GaussianBlur(dil.astype(np.float32), (0, 0), 9)
    sh = np.roll(sh, 6, axis=0) * (1 - dil) * 0.38
    f = img.astype(np.float32)
    f *= (1 - sh * a)[..., None]
    ra = (ring * a)[..., None]
    f = f * (1 - ra) + 255.0 * ra
    out = np.clip(f, 0, 255).astype(np.uint8)
    s = 1.0 + 0.03 * math.sin(math.pi * clamp(u / 0.45, 0, 1))  # 100 -> 103 -> 100 %
    fc = face_out(P, t, raw=True)
    cx, cy = ((fc[0] + fc[2]) / 2.0, (fc[1] + fc[3]) / 2.0) if fc else (W / 2.0, H / 2.0)
    if s > 1.0005:
        Mz = np.array([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]])
        out = cv2.warpAffine(out, Mz, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if fc is not None:                                         # the outline never lands on his face
        fw, fh = fc[2] - fc[0], fc[3] - fc[1]
        fx0, fy0 = int(max(0, fc[0] + 0.12 * fw)), int(max(0, fc[1] + 0.12 * fh))
        fx1, fy1 = int(min(W, fc[2] - 0.12 * fw)), int(min(H, fc[3] - 0.12 * fh))
        hit = int((ring[fy0:fy1, fx0:fx1] > 0.3).sum()) if fx1 > fx0 and fy1 > fy0 else 0
    else:
        hit = 0
    stats.setdefault('sticker', []).append((t, hit))
    return out


def v9b_cover(P, upright, outdir, stem):
    """NAME_cover.jpg 1080x1920: the best frame of him (sharp, frontal, mouth at rest = between words) with the hook
    big and a small North Realty bar; face + hook inside the centre 1080x1440 (Instagram's 3:4 grid crop)."""
    lut, vig = P.grade
    cands = []
    wt = [(w['s'], w['e']) for w in P.ref_words] if getattr(P, 'ref_words', None) else []
    ks = sorted(set((round(P.tl.o2s(w['so']), 2)) for w in P.words))
    lo, hi = (P.tl.o2s(0.0), P.tl.o2s(P.tl.dur - 0.05))
    shs = [x.get('sharp', 0) for x in P.samples if x.get('face')]
    med = float(np.median(shs)) if shs else 0.0
    for x in P.samples:
        f = x.get('face')
        if not f or not (lo <= x['t'] <= hi) or not f.get('lm'):
            continue
        if not any(abs(P.tl.s2o(x['t']) - P.tl.s2o(x['t'])) < 1 for _ in [0]):
            continue
        lm = f['lm']
        eye_w = abs(lm[1][0] - lm[0][0]) + 1e-3
        frontal = 1 - min(1.0, abs(lm[2][0] - (lm[0][0] + lm[1][0]) / 2.0) / (0.35 * eye_w)) - \
            min(1.0, abs(lm[1][1] - lm[0][1]) / (0.25 * eye_w))
        speaking = any(a - 0.02 <= x['t'] <= b + 0.02 for a, b in wt)
        cy = (f['y'] + f['h'] / 2.0)
        inside = 240 + 0.2 * f['h'] <= cy <= 1680 - 0.2 * f['h']
        sc = x.get('sharp', 0) / max(1.0, med) + 1.2 * frontal - (0.8 if speaking else 0) + (0 if inside else -5) + \
            0.5 * x.get('score', f.get('score', 0))
        cands.append((sc, x))
    if not cands:
        return None
    sc, best = max(cands, key=lambda c: c[0])
    fr = grab(upright, best['t'], (W, H))
    if fr is None:
        return None
    img = grade(fr, lut, vig)
    f = best['face']
    face = (f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h'])
    text = (P.hb['text'] if P.hb else (getattr(P, 'title_text', None) or (P.hookbox['text'] if P.hookbox else '')))
    words = text.replace('·', ' · ').split()
    groups = [g.strip() for g in re.split(r'\s+·\s+|\s*/\s*', text) if g.strip()] if '·' in text else None
    best_l = None
    for em in range(150, 89, -4):
        fl = font('blk', em)
        opts = []
        if groups:
            opts.append(groups if len(groups) <= 3 else [' · '.join(groups[:2]), ' · '.join(groups[2:])])
        for k in range(1, len(words)):
            opts.append([' '.join(words[:k]), ' '.join(words[k:])])
        opts.append([text])
        for ls in opts:
            if max(fl.getlength(l.upper()) for l in ls) <= 0.86 * W:
                best_l = (em, [l.upper() for l in ls])
                break
        if best_l:
            break
    em, lines = best_l
    sprs = [text_sprite([(l, WHITE)], 'blk', em, shadow=(0, 8, 14, 0.75, NAVY), stroke=(max(6, em // 14), NAVY))
            for l in lines]
    lh = cap_h('blk', em) * 1.38
    bh = lh * len(lines)
    ht = face[1] - 0.35 * (face[3] - face[1])
    if ht - 40 - bh >= 250:
        y0 = max(250, ht - 40 - bh)
        where = 'above his head'
    else:
        y0 = face[3] + 0.10 * (face[3] - face[1])
        where = 'under his chin'
    bl = Blitter()
    rects = []
    for j, (spr, inf) in enumerate(sprs):
        x = W / 2.0 - inf['text_w'] / 2.0 - inf['cap_x0']
        y = y0 + j * lh - inf['cap_y0']
        bl.blit(img, spr, x, y, 1.0, 'cover')
        rects.append((W / 2.0 - inf['text_w'] / 2.0, y0 + j * lh, W / 2.0 + inf['text_w'] / 2.0, y0 + j * lh + inf['cap_h']))
    # small North Realty bar
    fb = ImageFont.truetype(FONTS['blk'], 44)
    bar = Image.new('RGBA', (W, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(bar)
    bw = fb.getlength(BRAND) + 60
    d.rounded_rectangle([W / 2.0 - bw / 2.0, 10, W / 2.0 + bw / 2.0, 90], 40, fill=WARM + (255,))
    d.text((W / 2.0, 50), BRAND, font=fb, fill=NAVY + (255,), anchor='mm')
    by = 1560
    bl.blit(img, pil_to_pm(bar), 0, by, 1.0, 'cover')
    p = os.path.join(outdir, stem + '_cover.jpg')
    cv2.imwrite(p, img, [cv2.IMWRITE_JPEG_QUALITY, 93])
    hook_r = (min(r[0] for r in rects), min(r[1] for r in rects), max(r[2] for r in rects), max(r[3] for r in rects))
    crop = (0, 240, W, 1680)
    inside = lambda r: r[1] >= crop[1] and r[3] <= crop[3]
    x0, y0_, x1, y1 = [int(v) for v in face]
    lap = float(cv2.Laplacian(cv2.cvtColor(img[max(0, y0_):y1, max(0, x0):x1], cv2.COLOR_BGR2GRAY), cv2.CV_64F).var())
    P.cover = dict(path=p, t=best['t'], face=face, hook=hook_r, em=em, where=where, sharp=best.get('sharp', 0),
                   sharp_med=med, lap=lap, face_in=inside(face), hook_in=inside(hook_r),
                   hook_on_face=rect_hit(hook_r, face), lines=lines)
    return p


def v9b_events_big(P):
    """time spans with an explainer / card / big visual on screen (captions and headers alone don't count)."""
    sp = [(ex['t0'], ex['t1'], ex['type']) for ex in getattr(P, 'exps', [])]
    for c in getattr(P, 'gfx_cards', []):
        if c['kind'] == 'plan':
            sp.append((c['t0'], c['t1'], 'floor plan'))
        for s_ in c.get('shows', []):
            sp.append((s_['t0'], s_['t1'], 'photo card'))
    sp += [(b['t0'], b['t1'], 'big word') for b in P.bigwords]
    sp += [(g['t0'], g['t1'], 'icon') for g in P.visuals]
    return sorted(sp)


def v9b_hook_end(P):
    if P.hb or (P.hook_on and P.hookbox):
        return P.hook_t1
    if getattr(P, 'title', None) is not None:
        return TITLE_T1
    return 0.0


def v9b_labels(P):
    """every on-screen label -> (source, text)."""
    out = []
    ti = getattr(P, 'title', None)
    if P.hb:
        out.append(('hook', P.hb['text']))
    elif ti is not None:
        for g in re.split(r'\s*[·/]\s*', ti['text']):
            if g.strip():
                out.append(('cover title', g.strip()))
    for h in P.gfx_heads:
        out.append(('header', h['headline']))
    for c in P.gfx_cards:
        if c.get('label'):
            out.append(('card label', c['label']['text']))
        hl = c['item'].get('highlight')
        if isinstance(hl, dict) and hl.get('label'):
            out.append(('plan label', hl['label']))
    for ex in getattr(P, 'exps', []):
        for q in ex['parts']:
            if q.get('text') and not re.fullmatch(r'\d+', q['text'].strip()):
                out.append(('%s' % ex['type'], q['text']))
    for b in P.bigwords:
        out.append(('big word', b['text']))
    return out


def v9b_label_issue(P, txt, vocab):
    toks = [x for x in re.split(r'[\s·&+|,!?:.]+', txt.lower()) if x]
    cores = [_wcore(x) for x in toks]
    if not cores:
        return 'empty'
    if len(cores) > 4:
        return 'more than 4 words'
    if cores[0] in LABEL_ARTICLES:
        return 'leading article'
    if cores[0] in LABEL_BAD_START:
        return 'fragment (starts with "%s")' % toks[0]
    if len(cores) > 1 and cores[-1] in LABEL_BAD_END:
        return 'fragment (ends with "%s")' % toks[-1]
    bad = [x for x in toks if not v9_word_ok(x, vocab)]
    if bad:
        return 'not his words: %s' % ', '.join(bad)
    # his order, inside one sentence (fillers / articles may be dropped; digits and m2 are checked above)
    seq = [c for c in cores if not re.fullmatch(r'\d+|m²|m2', c)]
    numw = {v: k for k, v in NUMW.items()}
    for s in (P.sents or []):
        sw = []
        for k in s:                                          # "dry season" (a fix) / "well-presented": every piece
            w_ = P.words[k]['w'].lower()
            ps = [_wcore(x) for x in re.split(r'[\s-]+', w_) if _wcore(x)]
            if len(ps) > 1 and '-' in w_:
                sw.append({_wcore(w_)} | set(ps))
            else:
                sw += [{x} for x in ps] or [{_wcore(w_)}]
        j = 0
        for c in seq:
            while j < len(sw) and not (c in sw[j] or any(len(c) >= 3 and x.startswith(c) for x in sw[j])):
                j += 1
            if j >= len(sw):
                break
            j += 1
        else:
            return None
    return 'not in his order within one sentence'


def v9b_checks(P, stats, line, log):
    """the v9b checklist lines."""
    fpsf = float(P.fps)
    ck = P.checklist if getattr(P, 'checklist', None) is not None else {}
    exps = getattr(P, 'exps', [])
    # 1 v9c MEDIUM size (FAIL if bigger or smaller than its range)
    rows, bad = [], []
    for ex in exps:
        gm = ex['geom']
        wpct = 100.0 * gm['vis_w'] / W
        rule = ex.get('rule', 'far')
        ehard, epref, ehi = exp_erange(ex, rule)
        wlo, whi = exp_wrange(ex, rule)
        if ex.get('side_narrow'):
            wlo, whi = EXP_SIDE_W
        ilo, ihi = EXP_FAR_ICON if rule == 'far' else EXP_SELFIE_ICON
        icon = gm.get('icon', 0)
        why = []
        if not (ehard <= ex['em'] <= ehi):
            why.append('text %d px outside %d-%d' % (ex['em'], ehard, ehi))
        if icon and not (ilo <= icon <= ihi):
            why.append('icon %d px outside %d-%d' % (icon, ilo, ihi))
        if not (100 * wlo - 0.5 <= wpct <= 100 * whi + 0.5):
            why.append('%.0f %% wide outside %.0f-%.0f %%' % (wpct, 100 * wlo, 100 * whi))
        extra = ''
        if ex['type'] == 'map':
            e_ = next(e for e in gm['elems'] if e['kind'] == 'map')
            arm = e_['cw'] / float(e_['ch'])
            extra = ', card %d x %d (%.2f:1)' % (e_['cw'], e_['ch'], arm)
            if arm > EXP_MAP_AR + 0.01:
                why.append('map card wider than 16:9')
        fr = ex.get('free_rect')
        af = gm['w'] * gm['h'] / max(1.0, float((fr[2] - fr[0]) * (fr[3] - fr[1]))) if fr else 0.0
        if ex.get('far_body') and ex['type'] != 'map':
            extra += ', %.0f %% of its free area' % (100 * af)
            if af > EXP_FREE_AREA + 0.005 and af > ex.get('af_min', 0) + 0.01:
                why.append('%.0f %% of its free area > 55 %%' % (100 * af))
            elif af > EXP_FREE_AREA + 0.005:
                extra += ' (the smallest layout that fits this small free area: %.0f %%)' % (100 * ex.get('af_min', af))
        rows.append('%s %.0f %% wide%s, text %d px%s, %s rules%s' % (
            ex['type'], wpct, ' (tall narrow, beside him)' if ex.get('side_narrow') else '', ex['em'],
            (', icon %d px' % icon) if icon else '', rule, extra))
        if why:
            bad.append('%s: %s' % (ex['name'], ', '.join(why)))
    ok = not bad
    line(ok, 'explainer size (medium: far text 60-84 px (never < 56), icons 90-130 px, 35-60 %% wide (a tall narrow layout '
         'beside him 28-45 %%), <= 55 %% of its free area (or the smallest layout that fits); tip text 64-80 px, <= 70 %% wide; selfie / close text 52-68 px (never < 48), icons 70-100 px, 40-65 %% wide; '
         'map card 60-70 %% wide, never wider than 16:9): %s%s' % ('; '.join(rows) or '-',
                                                                (' - OUT OF RANGE: ' + '; '.join(bad)) if bad else ''))
    ck['explainer_size'] = (ok, '; '.join(rows) or 'no explainers')
    # 1b v9c no empty boxes
    emp = stats.get('exp_empty', [])
    ok = not emp
    line(ok, 'no empty boxes: every frame with an explainer panel / board / box shows its words or icon (%d explainer frames'
         ' checked; tip panels grow out of their badge on the first word)%s' % (
             len(stats.get('exp', [])), (': EMPTY %d frames %s' % (len(emp), emp[:4])) if emp else ''))
    ck['no_empty_boxes'] = (ok, '%d empty frames' % len(emp))
    # 2 v9c hands and body free (far framing)
    fb = [x for x in stats.get('exp_body', [])]
    badb = [(t, i, n) for t, i, n in fb if n > 0]
    fin = getattr(P, 'exp_body_final', None)
    finb = [x for x in (fin or []) if x[2] > 0]
    mh = [x for x in stats.get('map_hidden', []) if x[2] > 0]
    fars = [ex for ex in exps if ex.get('far_body')]
    ok = not badb and not finb and not mh
    line(ok, 'hands and body free: 0 px overlap between every far-framing explainer and his person mask (body, arms, '
         'hands; only a depth board / the map card may tuck behind his hair) - %d explainers, %d frames on the live mask%s; '
         'map pin / name / credit never behind him%s%s' % (
             len(fars), len(fb), (', final render re-detected %d frames' % len(fin)) if fin is not None else
             ' (final render: not rendered yet)', (': BODY %s' % badb[:4]) if badb else '',
             ((': FINAL %s' % finb[:4]) if finb else '') + ((': MAP %s' % mh[:3]) if mh else '')))
    ck['hands_body_free'] = (ok, '%d far explainers, %d frames, %d final frames' % (len(fars), len(fb), len(fin or [])))
    # 3 clean labels
    vocab = v9_said_vocab(P)
    labs = v9b_labels(P)
    issues = [(src, txt, v9b_label_issue(P, txt, vocab)) for src, txt in labs]
    badl = [(s_, t_, i_) for s_, t_, i_ in issues if i_]
    ok = not badl
    line(ok, 'labels read as a complete idea (1-4 of his words, his order, one sentence, no leading article): %s%s' % (
        ', '.join('"%s"' % t_ for _, t_, _ in issues), (' - BAD: ' + '; '.join('"%s" %s' % (t_, i_) for _, t_, i_ in badl))
        if badl else ''))
    ck['labels'] = (ok, ', '.join('"%s"' % t_ for _, t_, _ in issues))
    # 4 no gaps: <= 6 s without an explainer / card / big visual; every sentence; the call to action shown
    sp = v9b_events_big(P)
    a0 = v9b_hook_end(P) + 1.0
    end = P.speech_end
    cur, gap_max, gap_at = a0, 0.0, (a0, a0)
    for a, b, _ in sp:
        if b <= cur:
            continue
        if a > cur and a - cur > gap_max:
            gap_max, gap_at = a - cur, (cur, a)
        cur = max(cur, b)
    if end - cur > gap_max:
        gap_max, gap_at = end - cur, (cur, end)
    unexpl = []
    hook_e = v9b_hook_end(P)
    for s in (P.sents or []):
        ta, tb = P.words[s[0]]['so'], P.words[s[-1]]['eo']
        txt = ' '.join(P.words[k]['w'] for k in s)
        if ta < hook_e:
            continue
        if re.search(r'north realty', txt, re.I) and tb >= P.speech_end - 0.3:
            continue                                     # the sign-off: the end card carries it
        if not any(a < tb and b > ta for a, b, _ in sp):
            unexpl.append(txt)
    cta_said = any(CTA_RE.search(' '.join(P.words[k]['w'] for k in s)) for s in (P.sents or []))
    cta_shown = any(ex['type'] == 'cta' for ex in exps)
    ok = gap_max <= 4.5 + 1e-6 and not unexpl and (cta_shown or not cta_said)
    line(ok, 'longest stretch without an explainer %.2fs (%.2f-%.2fs) <= 4.5 s (explainer / card / big visual), from 1 s after the '
         'hook to the end card; every sentence explained%s; call to action %s' % (
             gap_max, gap_at[0], gap_at[1], (': NOT EXPLAINED ' + ' | '.join(unexpl)) if unexpl else '',
             'shown' if cta_shown else ('NOT SHOWN' if cta_said else 'not said')))
    ck['no_gaps'] = (ok, 'longest %.2fs; %d sentences unexplained; CTA %s' % (gap_max, len(unexpl),
                                                                            'shown' if cta_shown else 'missing'))
    # 6 depth
    dex = [ex for ex in exps if ex.get('depth')]
    und = [(round(t, 2), i, u) for t, i, u in stats.get('exp_under', []) if u > 0 and exps[i].get('depth')]
    fl = [x[2] for x in stats.get('depth_flick', [])]
    p95 = float(np.percentile(fl, 95)) if fl else 0.0
    used = sorted(set(i for t, i in stats.get('depth', [])))
    ok = not und and p95 < 0.035 and len(dex) <= 2
    line(ok, 'depth: %s; text / icons under his mask %d px; mask edge flicker p95 %.4f (< 0.035)%s' % (
        ', '.join('%s %.1f-%.1fs (%d frames behind him)' % (ex['name'], ex['t0'], ex['t1'],
                                                           sum(1 for t, i in stats.get('depth', []) if i == ex['idx']))
                  for ex in dex) or 'not used', sum(u for _, _, u in und), p95, (': ' + str(und[:4])) if und else ''))
    ck['depth'] = (ok, ', '.join(ex['name'] for ex in dex) or 'not used')
    # 6b person effects
    st = getattr(P, 'sticker', None)
    sh = [h for t, h in stats.get('sticker', []) if h > 0]
    nt = getattr(P, 'nametag', None)
    nt_bad = []
    caps = {int(round(t * fpsf)): r for t, r in stats.get('cap_draw', [])}
    for t, kind, r, name in stats['gfx']:
        if kind != 'nametag':
            continue
        f = face_any(P, t)
        if f is not None and rect_hit(r, _head_rect(f, 0)):
            nt_bad.append((round(t, 2), 'face'))
        c = caps.get(int(round(t * fpsf)))
        if c is not None and rect_hit(r, c):
            nt_bad.append((round(t, 2), 'caption'))
    ok = not sh and not nt_bad
    line(ok, 'person effects: sticker pop %s; name tag %s; %s; live video only (no freeze-frame), lip sync kept%s' % (
        ('%s, outline on his face %d frames' % (st['where'], len(sh))) if st else 'not used (selfie close-up)',
        ('"Umesh Patel · North Realty" %.1f-%.1fs at %s' % (nt['t0'], nt['t1'], [round(v) for v in nt['rect']]))
        if nt and nt.get('rect') else 'not used', P.pointer_note, (': ' + str(nt_bad[:4])) if nt_bad else ''))
    ck['person_effects'] = (ok, 'sticker %s; name tag %s; %s' % ('yes' if st else 'no', 'yes' if nt else 'no',
                                                                P.pointer_note))
    # 8 cover
    cv = getattr(P, 'cover', None)
    if cv is not None:
        ok = cv['face_in'] and cv['hook_in'] and not cv['hook_on_face'] and cv['em'] * 360.0 / W >= 30 and \
            cv['sharp'] >= 0.8 * cv['sharp_med']
        line(ok, 'cover %s: frame %.2fs (source), face sharp (%.0f vs clip median %.0f), hook "%s" %d px = %.0f px at 360 '
             'wide, %s; face and hook inside the 3:4 crop (240-1680 px): %s' % (
                 os.path.basename(cv['path']), cv['t'], cv['sharp'], cv['sharp_med'], ' / '.join(cv['lines']), cv['em'],
                 cv['em'] * 360.0 / W, cv['where'], 'yes' if cv['face_in'] and cv['hook_in'] else 'NO'))
        ck['cover'] = (ok, '%s, hook %d px' % (os.path.basename(cv['path']), cv['em']))
    P.checklist = ck




def main():
    ap = argparse.ArgumentParser(description='North Realty Edit Kit ' + VERSION)
    ap.add_argument('input', nargs='?')
    ap.add_argument('--out', default=None)
    ap.add_argument('--whisper', default=os.environ.get('NR_WHISPER', 'small.en'))
    ap.add_argument('--type', default=None, choices=list(LEVELS))
    ap.add_argument('--checks', action='store_true')
    ap.add_argument('--keep-work', action='store_true')
    ap.add_argument('--photos', default=None, help='JSON list of {"file":..., "label":...}')
    ap.add_argument('--icon-sheet', default=None, help='write an image of every icon with its name')
    ap.add_argument('--footage', default=None, help='v6: property tour video = the B-roll library')
    ap.add_argument('--shots', default=None, help='v6: labelled shot list (JSON) for --footage')
    ap.add_argument('--detect-shots', default=None, help='v6: write a draft shot list (to label) for --footage')
    ap.add_argument('--shot-sheet', default=None, help='v6: contact sheet image of the shot library')
    ap.add_argument('--suffix', default='_NR_edit_' + VERSION)
    for fl, hlp in (('big-captions', 'v1-size captions, no pop'), ('text-behind', 'normal hook box instead'),
                    ('bg-pop', 'no background blur/darken'), ('big-words', 'no big keyword words'),
                    ('motion', 'no push-in / zoom-punch'), ('sfx', 'no sound effects'),
                    ('visuals', 'no spoken visuals (icons/photos)'), ('end-anim', 'static end card'),
                    ('progress', 'no progress bar'), ('hook', 'no hook title at all'),
                    ('kinetic-hook', 'v7: no 115%% zoom-in / word-by-word hook'),
                    ('transitions', 'v7: hard cuts only'), ('impact', 'v7: no shake + hit'),
                    ('kinetic-captions', 'v7: v6 phrase pop captions'), ('cinematic', 'v7: v6 grade, no grain'),
                    ('whole-room', 'v7: v6 centre-crop B-roll'), ('bubble-pop', 'v7: v6 bubble'),
                    ('pace', 'v7: no extra punch-ins for pace')):
        ap.add_argument('--no-' + fl, action='store_true', help=hlp)
    ap.add_argument('--name', default=None, help='output file name (without .mp4), default <input><suffix>')
    ap.add_argument('--graphics', default=None, help='v8: graphics plan JSON (topic headers, tips, photo cards, '
                    'floor plan)')
    ap.add_argument('--no-denoise', action='store_true', help='v8e: keep the original room sound')
    ap.add_argument('--sfx', action='store_true', help='(v8e flag; v8i: sound design is on by default)')
    ap.add_argument('--gfx-sheet', default=None, help='v8: draw every line-icon + a sample header and tip')
    ap.add_argument('--preview', default=None, help='v8g: render only these output seconds at 540p, e.g. '
                    '"0-3,12.5-18,end" (fast check of the parts that changed); no audio, no final checks')
    ap.add_argument('--no-verify', action='store_true', help='v8g: skip the final-render frame + word check')
    ap.add_argument('--storyboard', default=None, help='v9: storyboard.md (director step) - one row per idea he says; '
                    'the kit turns it into explainer / card items of the plan')
    ap.add_argument('--recheck', action='store_true', help='v9: re-run every check on the existing render (no new '
                    'render; needs --keep-work and an earlier full render of the same plan)')
    ap.add_argument('--no-explainers', action='store_true', help='v9: switch the explainers, the director step and the '
                    'auto layout off (v8i behaviour, for comparison)')
    ap.add_argument('--headers', default='auto', choices=('auto', 'on', 'off'),
                    help='v8i: topic headers - auto (default: only where a big one fits above his head), on, off')
    args = ap.parse_args()
    t_start = time.time()
    opt = Opt()
    for fl in ('big_captions', 'text_behind', 'bg_pop', 'big_words', 'motion', 'sfx', 'visuals', 'end_anim',
               'progress', 'hook', 'kinetic_hook', 'transitions', 'impact', 'kinetic_captions', 'cinematic',
               'whole_room', 'bubble_pop', 'pace'):
        setattr(opt, fl, not getattr(args, 'no_' + fl))
    opt.sfx = not args.no_sfx                                           # v8i: word-triggered sound design, on
    opt.impact = False                                                  # v8h: no camera shake - his face stays sharp

    if args.gfx_sheet and not args.input:                               # v8 review sheet
        FONTS.update(setup_fonts(os.path.join(os.path.dirname(os.path.abspath(args.gfx_sheet)), '.nr_cache')))
        n = gfx_sheet(args.gfx_sheet)
        log('graphics sheet: %d line-icons + header + tip -> %s' % (n, args.gfx_sheet))
        return
    if args.icon_sheet and not args.input:
        FONTS.update(setup_fonts(os.path.join(os.path.dirname(os.path.abspath(args.icon_sheet)), '.nr_cache')))
        n = icon_sheet(args.icon_sheet)
        log('icon sheet: %d icons -> %s' % (n, args.icon_sheet))
        return
    if (args.detect_shots or args.shot_sheet) and not args.input:      # v6 shot-library tools
        cache = os.path.join(os.path.dirname(os.path.abspath(args.detect_shots or args.shot_sheet)), '.nr_cache')
        FONTS.update(setup_fonts(cache))
        if args.detect_shots:
            if not args.footage:
                ap.error('--detect-shots needs --footage')
            shots, ffps, fdur = detect_shots(args.footage)
            json.dump(dict(footage=os.path.abspath(args.footage), labels=SHOT_LABELS, shots=shots),
                      open(args.detect_shots, 'w'), indent=1)
            log('shot detection: %d shots in %.1fs of footage -> %s (fill in "label", set "use": false for shots '
                'with burned-in text or a logo)' % (len(shots), fdur, args.detect_shots))
            sp = os.path.splitext(args.detect_shots)[0] + '_sheet.jpg'
            shot_sheet(args.footage, load_shots(args.detect_shots)[0], sp)
            log('contact sheet -> ' + sp)
        if args.shot_sheet:
            shots, foot = load_shots(args.shots, args.footage)
            shot_sheet(foot, shots, args.shot_sheet)
            log('contact sheet -> ' + args.shot_sheet)
        return
    if not args.input:
        ap.error('input clip required')
    src = os.path.abspath(args.input)
    stem_ = os.path.splitext(os.path.basename(src))[0]
    outdir = os.path.abspath(args.out or os.path.dirname(src))
    os.makedirs(outdir, exist_ok=True)
    work = os.path.join(outdir, stem_ + '_nr_work')
    os.makedirs(work, exist_ok=True)
    final = os.path.join(outdir, (args.name or (stem_ + args.suffix)) + '.mp4')
    stem_ = args.name or stem_
    P = Plan()
    P.opt = opt
    P.capcache = {}

    log('=' * 70 + '\nNORTH REALTY EDIT KIT %s  -  %s' % (VERSION, os.path.basename(src)))
    fonts = setup_fonts(os.path.join(outdir, '.nr_cache'))
    FONTS.update(fonts)
    log('font: ' + fonts['source'])
    if args.icon_sheet:
        icon_sheet(args.icon_sheet)
    P.only = [float(x) for x in os.environ['NR_ONLY'].split(',')] if os.environ.get('NR_ONLY') else None
    P.gfx_plan = load_graphics(args.graphics) if args.graphics else None   # v8
    P.exp_on = not args.no_explainers                                    # v9
    P.sb_rows, P.exps, P.exp_log, P.exp_skipped = None, [], [], []
    if args.storyboard and P.exp_on:                                     # v9 A: the director step
        P.sb_rows = read_storyboard(args.storyboard)
        if P.gfx_plan is None:
            P.gfx_plan = dict(items=[], path=None)
        base_ = os.path.dirname(os.path.abspath(args.storyboard))
        have = {(it['type'], os.path.basename(it.get('image', '') or ''), str(it.get('start'))) for it in P.gfx_plan['items']}
        add_ = [it for it in storyboard_to_items(P.sb_rows, base_)
                if (it['type'], os.path.basename(it.get('image', '') or ''), str(it.get('start'))) not in have
                and not (it['type'] == 'photo' and any(x['type'] == 'photo' and os.path.basename(x['image']) ==
                                                       os.path.basename(it['image']) for x in P.gfx_plan['items']))]
        for it in add_:
            if it['type'] == 'photo':
                it['image'] = it['image'] if os.path.isabs(it['image']) else os.path.join(base_, it['image'])
        merged = dict(P.gfx_plan, items=[{k: v for k, v in it.items() if k not in ('idx', 't_word')}
                                         for it in P.gfx_plan['items']] + add_)
        merged.pop('path', None)
        os.makedirs(os.path.abspath(args.out or os.path.dirname(os.path.abspath(args.input or '.'))), exist_ok=True)
        mp_ = os.path.join(os.path.abspath(args.out or os.path.dirname(os.path.abspath(args.input))),
                           (args.name or os.path.splitext(os.path.basename(args.input))[0]) + '_plan_v9.json')
        json.dump(merged, open(mp_, 'w'), indent=1)
        P.gfx_plan = load_graphics(mp_)
        log('storyboard: %s (%d ideas: %s) -> %d plan items -> %s' % (
            os.path.basename(args.storyboard), len(P.sb_rows), ', '.join(r['type'] for r in P.sb_rows), len(add_),
            os.path.basename(mp_)))
    elif args.storyboard:
        log('storyboard given, but --no-explainers: v8i behaviour')
    P.headers_mode = args.headers                                       # v8i
    P.gfx_on, P.gfx_heads, P.gfx_cards, P.gfx_ready = False, [], [], False
    if P.gfx_plan:
        log('graphics plan: %s (%d items)' % (os.path.basename(args.graphics), len(P.gfx_plan['items'])))
    P.photos = load_photos(args.photos) if (args.photos and opt.visuals) else {}
    if args.photos:
        log('photos: ' + (', '.join('%s -> %s' % (v['label'], k) for k, v in P.photos.items()) or 'none usable'))
    P.shots, P.footage, P.broll, P.broll_log, P.icon_moves = [], None, [], [], []
    P.sr, P.transitions, P.impacts, P.pace_added = None, [], [], []
    if args.footage or args.shots:                                     # v6 shot library
        if not (args.footage and args.shots):
            ap.error('--footage and --shots go together')
        P.shots, P.footage = load_shots(args.shots, args.footage)
        if not os.path.exists(P.footage):
            raise SystemExit('footage not found: %s' % P.footage)
        score_shots(P.footage, P.shots)                                 # v7 shot scores + camera direction
        P.sr, sr_note = load_sr() if opt.whole_room else (None, 'v6 crop')
        log('shot scores (0-10 = 40 % sharp + 35 % exposure + 25 % clean): ' + ', '.join(
            '#%02d %s %.1f' % (s['id'], s['label'], s['score10']) for s in P.shots if 'score10' in s))
        log('B-roll upscale: ' + sr_note)
        us = [s for s in P.shots if s['use'] and s['label']]
        log('shot library: %d shots, %d usable (%s); dropped: %s' % (
            len(P.shots), len(us), ', '.join(sorted(set(s['label'] for s in us))),
            ', '.join('#%02d %s' % (s['id'], s.get('note', '')) for s in P.shots if not s['use']) or 'none'))

    # 1 NORMALISE
    info = probe(src)
    P.fps = info['fps']
    upright = os.path.join(work, 'upright.mkv')
    P.upright_path = upright
    stamp = src_stamp(src)                                          # v8g work cache (--keep-work)
    if cache_ok(work, 'upright', stamp, [upright]):
        mode, up = json.load(open(os.path.join(work, 'upright.json')))
        log('    (work cache: upright video re-used)')
    else:
        mode, up = normalise(src, info, upright)
        json.dump([mode, up], open(os.path.join(work, 'upright.json'), 'w'))
        cache_put(work, 'upright', stamp)
    ui = probe(upright)
    dur = ui['dur']
    log('[1] normalise: source %dx%d (rotation %d), %.3f fps -> upright 1080x1920 %s%s, %.2fs'
        % (info['w'], info['h'], info['rot'], float(info['fps']), mode,
           ' (upscaled lanczos + unsharp)' if up else '', dur))
    wav48, wav16 = os.path.join(work, 'voice48.wav'), os.path.join(work, 'voice16.wav')
    raw16 = os.path.join(work, 'voice16_orig.wav')                  # v8f: pauses measured on the original sound
    st_a = _stamp(stamp, 'denoise' if not args.no_denoise else 'raw')
    if cache_ok(work, 'audio', st_a, [wav48, wav16, raw16]):
        P.denoise = json.load(open(os.path.join(work, 'audio.json')))
        log('    (work cache: clean audio re-used)')
    else:
        run(['ffmpeg', '-v', 'error', '-y', '-i', upright, '-vn', '-ac', '2', '-ar', '48000', wav48])
        P.denoise = None
        run(['ffmpeg', '-v', 'error', '-y', '-i', wav48, '-ac', '1', '-ar', '16000', raw16])
        if not args.no_denoise:                                     # v8e: only his voice may be heard
            P.denoise = denoise_voice(wav48, work, os.path.join(outdir, '.nr_cache'))
        run(['ffmpeg', '-v', 'error', '-y', '-i', wav48, '-ac', '1', '-ar', '16000', wav16])
        json.dump(P.denoise, open(os.path.join(work, 'audio.json'), 'w'))
        cache_put(work, 'audio', st_a)
    if P.denoise:
        log('[1b] noise removal: ' + P.denoise)

    # 2 TRANSCRIBE
    wj = os.path.join(work, 'words.json')
    st_w = _stamp(st_a, args.whisper)
    if cache_ok(work, 'words', st_w, [wj]):
        words = json.load(open(wj))
        log('    (work cache: transcript re-used)')
    else:
        words = transcribe(wav16, args.whisper)
        json.dump(words, open(wj, 'w'))
        cache_put(work, 'words', st_w)
    P.src_words = [dict(w) for w in words]                          # v8g: as heard, for the final word check
    fixes = fix_brand_words(words)
    if P.gfx_plan and P.gfx_plan.get('fixes'):                          # v8: caption words the audio supports
        fixes += apply_word_fixes(words, P.gfx_plan['fixes'])
    P.transcript = ' '.join(w['w'] for w in words)
    log('[2] transcript (%d words)%s:\n    %s' % (len(words), ('; brand fixes: ' + ', '.join(fixes)) if fixes else '',
                                                  P.transcript or '(no speech)'))

    P.select, sel_log = (plan_select(words, P.gfx_plan) if P.gfx_plan else ({}, []))   # v8g: take / sentences
    for m_ in sel_log:
        log('    plan: ' + m_)

    # 3 CLASSIFY
    aj = os.path.join(work, 'analyse.json')
    if cache_ok(work, 'analyse', stamp, [aj, aj + '.npy']):
        samples, detkind, nfr = json.load(open(aj))
        motion = np.load(aj + '.npy')
        log('    (work cache: face track re-used)')
    else:
        samples, motion, detkind, nfr = analyse(upright, P.fps, dur)
        json.dump([samples, detkind, nfr], open(aj, 'w'), default=float)
        np.save(aj + '.npy', motion)
        cache_put(work, 'analyse', stamp)
    P.samples, P.track = samples, FaceTrack(samples)
    rng_ = None                                                     # v8g: classify only the part that is used
    ks_ = [i for i in range(len(words)) if i not in P.select]
    if P.select and ks_:
        rng_ = (max(0.0, words[ks_[0]]['s'] - 0.3), min(dur, words[ks_[-1]]['e'] + 0.3))
    ctype, why, m = classify([words[i] for i in ks_], [x for x in samples if rng_ is None or rng_[0] <= x['t'] <= rng_[1]],
                             (rng_[1] - rng_[0]) if rng_ else dur)
    if args.type:
        ctype, why = args.type, 'forced with --type'
    P.ctype = ctype
    P.face_h = m.get('face_height', 0.0)
    log('[3] TYPE = %s  (%s)\n    measured: %s  [face detector: %s, %d frames sampled]'
        % (ctype, why, ', '.join('%s=%s' % kv for kv in m.items()), detkind, len(samples)))

    # 4 CUT (+ v2: drop false starts, repeated takes, unfinished last sentence)
    env = audio_env(raw16 if os.path.exists(raw16) else wav16)
    thr = refine_words(words, env)
    sub = [i for i in range(len(words)) if i not in P.select]       # v8g: false starts etc. inside the take used
    drop = [(sub[j], r) for j, r in (clean_takes([words[i] for i in sub]) if sub else [])]
    drop = sorted(drop + list(P.select.items()))
    drop_idx = {i for i, _ in drop}
    dropped_words = [words[i] for i in sorted(drop_idx)]
    kept = [w for i, w in enumerate(words) if i not in drop_idx]
    P.ref_words = [dict(P.src_words[i], rs=words[i].get('rs', words[i]['s']), re=words[i].get('re', words[i]['e']))
                   for i in range(len(words)) if i not in drop_idx]   # v8g: for the word check (as heard)
    if drop:
        own = [(i, r) for i, r in drop if i not in P.select]
        log('    dropped: %d words by the plan (other takes / left-out sentences)%s' % (
            len(P.select), ('; not real words of the take: ' + '; '.join('"%s" (%s)' % (words[i]['w'], r)
                                                                          for i, r in own)) if own else ''))
    if ctype == 'WALKTHROUGH' or not kept:
        start, end, removed = plan_cuts_walkthrough(motion, P.fps, kept, dur)
    else:
        start, end, removed = plan_cuts_speech(kept, env, thr, dur, ctype, P.track, dropped_words)
    segs = to_segments(start, end, removed, P.fps)
    P.tl = Timeline(segs, P.fps)
    for w in kept:
        w['so'], w['eo'] = P.tl.s2o(w.get('rs', w['s'])), P.tl.s2o(w.get('re', w['e']))
    P.words = kept
    P.sents = sentences_of(kept) if kept else []
    P.speech_end = P.tl.dur
    P.n_cuts = len(segs) - 1
    P.last_complete = sentence_complete(kept, P.sents[-1]) if P.sents else True
    log('[4] cut: %d pauses/breaths removed, kept %d pieces, %.2fs -> %.2fs (+%.1fs end card)'
        % (len([r for r in removed if r[1] - r[0] > 1 / float(P.fps)]), len(segs), dur, P.tl.dur, END_DUR))
    if P.sents:
        log('    last sentence: "%s" -> %s' % (' '.join(kept[k]['w'] for k in P.sents[-1]),
                                               'complete' if P.last_complete else 'INCOMPLETE'))

    # 5-8 PLAN
    P.key_sent = None
    if P.sents:
        cta = [i for i, s in enumerate(P.sents) if CTA_RE.search(' '.join(kept[k]['w'] for k in s))]
        num = [i for i, s in enumerate(P.sents) if any(re.search(r'\d|\$|%', kept[k]['w']) for k in s)]
        P.key_sent = cta[-1] if cta else (num[0] if num else len(P.sents) - 1)
        if P.key_sent == 0 and len(P.sents) > 1:
            P.key_sent = len(P.sents) - 1
    P.zones = make_zones(P)
    refresh_crops(P)
    P.cap_em = CAP_EM if opt.big_captions else CAP_EM_V1
    P.grade = make_grade(opt.cinematic)
    P.grain = make_grain() if opt.cinematic else None
    P.kh_on = bool(opt.kinetic_hook and kept and ctype != 'WALKTHROUGH')
    P.talk_lab = talk_reference(upright, dur) if (P.shots and opt.cinematic) else None
    # hook
    P.hook_on = bool(opt.hook and kept)
    P.hook_words = None
    if P.gfx_plan is not None:                                           # v8: hook from the plan
        opt.bg_pop = False                           # v8b: the real background as filmed - no blur, no cut-out
        hk = P.gfx_plan.get('hook')
        if hk is False or (isinstance(hk, str) and hk.lower() in ('header', 'none', 'off')):
            P.hook_on = False
            P.kh_on = False                          # v8b: the first header is the cover; no zoom-blur start
        elif isinstance(hk, str) and hk.strip():
            P.hook_words = hk.split()
        if args.headers != 'on' and (hk is None or hk is False or (isinstance(hk, str) and hk.lower() in
                                                                   ('header', 'none', 'off'))):
            hs = [it.get('headline') for it in P.gfx_plan.get('items', []) if it['type'] in ('header', 'tip')]
            if hs:                                   # v8i: a hook always - the first topic's words when no header
                hk = hs[0]
                P.hook_on, P.hook_words = bool(kept), hk.split()
        P.title_text = None
        P.hook_cover = True                          # v8i: frame 0 = cover: the whole hook from the first frame
        if P.hook_words and getattr(P, 'face_h', 0) >= SELFIE_FACE_H:
            P.title_text = ' '.join(P.hook_words)    # v8i: selfie - a big cover title instead of text behind his head
            P.hook_on = False
            P.kh_on = False                          # and no 115 % hook zoom under it
    P.hook_t0, P.hook_t1 = HOOK_T0, min(HOOK_T1, P.speech_end)
    P.hb, P.hookbox = None, None
    if P.hook_on:
        if ctype == 'WALKTHROUGH':
            pg = [c for c in find_numbers(P) if c['money']]
            ht = (compact_money(pg[0]['val'], pg[0]['txt']) if pg else None)
            P.hook_on = bool(ht)
        else:
            ht = make_hook_text(P)
        if P.hook_on and opt.text_behind and ctype != 'WALKTHROUGH' and any(s['face'] for s in samples):
            hb = make_hook_behind_text(P)
            if hb:
                P.hb = build_hook_behind(P, hb)
                P.hb['want_head'] = TOPMIN + 0.86 * P.hb['block_h']
                place_hook_behind(P.hb, TOPMIN)
        if P.hook_on and ht:
            P.hookbox = layout_hook_box(P, ht) or layout_hook_box(P, ' '.join(ht.split()[:4]))
        if P.hook_on and not P.hb and not P.hookbox:
            P.hook_on = False
    # v6: B-roll of the real home first (it wins over icons), then spoken visuals, big words, punches
    if P.shots:
        if ctype == 'WALKTHROUGH' or not kept:
            log('    footage given, but this is a WALKTHROUGH clip without talk - v5 WALKTHROUGH behaviour, no B-roll')
        else:
            schedule_broll(P)
    P.visuals = schedule_visuals(P)
    P.bigwords = choose_big_words(P)
    if P.gfx_plan is not None:                       # v8g: the plan's headers / cards win; spoken icons and big
        gfx_setup(P, P.gfx_plan)                     # words stay wherever nothing says the same thing
        gfx_filter_spoken(P)
    trim_for_bigwords(P)
    for b in P.bigwords:
        em = BIG_MAX
        while em > BIG_MIN and tw('blk', b['text'], em) > 0.84 * W:
            em -= 4
        b['em'] = em
        b['sprite'] = text_sprite(b['runs'], 'blk', em, shadow=(0, 10, 16, 0.75, NAVY),
                                  stroke=(max(4, int(round(em * 0.045))), NAVY))
    for g in P.visuals:
        layout_group(P, g)
    P.punches = sorted([b['t0'] for b in P.bigwords] + [g['t0'] for g in P.visuals])
    for g in P.visuals:                                     # photo: move him down so his head sits under the card
        if g.get('photo'):
            g['person_dy'] = 0.0
    P.widened = force_wide_for_visuals(P)
    dropped_vis = solve_headroom(P)
    plan_pace(P)                                            # v7: a change every 1.5-2.5 s
    if getattr(P, 'pace_added', None):
        log('    pace: added punch-in cuts at ' + ', '.join('%.2fs (%d%%)' % x for x in P.pace_added))
    for g in P.visuals:
        if g.get('photo'):
            z = zone_at(P, g['t0'])
            g['person_dy'] = max(0.0, (0.45 * H + 50) - z['anchor'][1])
    # big word placement (where the caption would be - below the chin)
    for b in list(P.bigwords):
        fs = faces_out(P, b['t0'], b['t1'], 0.04)
        fb = max([f[3] for _, f in fs], default=0.0)
        spr, inf = b['sprite']
        while True:
            hh = inf['cap_h'] * 1.0
            top = max(fb + 46, CAP_MIN_Y - 60)
            if top + hh * 1.05 <= CAP_MAX_Y or b['em'] <= BIG_MIN:
                break
            b['em'] -= 10
            b['sprite'] = text_sprite(b['runs'], 'blk', b['em'], shadow=(0, 10, 16, 0.75, NAVY),
                                      stroke=(max(4, int(round(b['em'] * 0.045))), NAVY))
            spr, inf = b['sprite']
        top = min(top, CAP_MAX_Y - hh * 1.05)
        b['cx'], b['cy'] = CAP_CX, top + hh / 2
        b['rect'] = (CAP_CX - inf['text_w'] / 2 * 1.35, b['cy'] - hh / 2 * 1.35, CAP_CX + inf['text_w'] / 2 * 1.35,
                     b['cy'] + hh / 2 * 1.35)
        if any(rect_hit((b['rect'][0], b['cy'] - hh / 2, b['rect'][2], b['cy'] + hh / 2), f) for _, f in fs):
            P.bigwords.remove(b)
            log('    (big word "%s" dropped: no room under the chin)' % b['text'])
    P.punches = sorted([b['t0'] for b in P.bigwords] + [g['t0'] for g in P.visuals])
    hs = best_headshot(P, upright)
    P.headshot, P.headshot_t = (hs if hs else (None, None))
    # text-behind-head: segment the hook frames, keep >= 60 % readable or fall back to the hook box
    P.hb_note = ''
    if P.hb is not None:
        res, why_ = hook_prepass(P, upright)
        if res is None:
            P.hb_note = 'text-behind-head fallback to the hook box: ' + why_
            log('    ' + P.hb_note)
            P.hb = None
            solve_headroom(P)
        else:
            P.hb['plan_vis'] = res
    if P.gfx_on:                                                         # v8: where he sits under the graphics
        gfx_prepare_layout(P, upright)
        gfx_after_layout(P)
        if plan_pace(P):                                                 # v8g: pace again after the card zones
            log('    pace (after the cards): punch-in cuts at ' + ', '.join('%.2fs (%d%%)' % x for x in P.pace_added))
            gfx_prepare_layout(P, upright)
    place_visuals(P)                                                     # v8g: icons below the header line
    P.cap_keep = set()                                                  # v8f: phrases kept in one caption
    for ph in (P.gfx_plan or {}).get('keep', []) if P.gfx_plan else []:
        ij = gfx_find_idx(P, ph)
        if ij:
            P.cap_keep |= {(q, q + 1) for q in range(ij[0], ij[1])}
    P.caps = layout_captions(P) if kept else []
    plan_bubbles(P)

    log('[5] punch-ins: ' + '  '.join('%.1f-%.1fs %s %d%%%s' % (z['t0'], z['t1'], z['level'], round(z['z'] * 100),
                                                                ' +%dpx headroom' % z['shift'] if z['shift'] else '')
                                       for z in P.zones))
    log('    motion: %s' % ('push-in 100->104%% in every shot, %d zoom-punches (+8%%)' % len(P.punches)
                            if opt.motion else 'off'))
    log('[6] captions: %d phrases (2-4 words), Montserrat Black %dpx em (cap height %dpx), pop 85->105->100%%, '
        'karaoke orange' % (len(P.caps), P.cap_em, cap_h('blk', P.cap_em)))
    log('[7] spoken visuals (HERO): ' + ('; '.join('%.1f-%.1fs %s' % (g['t0'], g['t1'], ' + '.join(
        '%s"%s"->%s "%s"' % (('photo ' if g.get('photo') else ''), c['word'], c['icon'], c['label']) for c in g['chips']))
        for g in P.visuals) or 'none') + (('  (dropped, no room: %s)' % ', '.join(dropped_vis)) if dropped_vis else ''))
    if P.widened:
        log('    wide shot kept during: %s (no room beside his head in the zoomed shot)' % ', '.join(P.widened))
    log('    big words: ' + (', '.join('"%s" %.1f-%.1fs' % (b['text'], b['t0'], b['t1']) for b in P.bigwords) or 'none'))
    if P.shots:
        log('[7b] B-roll of the home: ' + ('; '.join('%.1f-%.1fs "%s" -> shot #%02d %s (%d%% speed)' % (
            b['t0'], b['t1'], b['word'], b['shot']['id'], b['label'], round(100 * b['speed'])) for b in P.broll)
            or 'none'))
        for t, w, what in sorted(P.broll_log):
            log('      %5.2fs "%s": %s' % (t, w, what))
        for lab, t, nt in P.icon_moves:
            log('      icon "%s" at %.2fs meets a B-roll -> %s' % (lab, t, ('moved to %.2fs (said again)' % nt)
                                                                    if nt is not None else 'dropped'))
    if P.hook_on:
        if P.hb:
            log('[8] hook BEHIND the head: "%s" (%s) %dpx, top %dpx, planned: letters readable %d%%, worst letter '
                '%d%% visible, pixels %d%%' % (P.hb['text'], ' / '.join(P.hb['lines']), P.hb['em'], P.hb['top'],
                                              round(P.hb['plan_vis'][3] * 100), round(P.hb['plan_vis'][4] * 100),
                                              round(P.hb['plan_vis'][1] * 100)))
        else:
            log('[8] hook box: "%s"' % (P.hookbox['text'] if P.hookbox else '-'))

    if P.gfx_on:                                                          # v8 log
        log('[8b] graphics plan: %d headers, %d cards / plan' % (len(P.gfx_heads), len(P.gfx_cards)))
        for c in P.gfx_cards:
            log('     %s %s %.2f-%.2fs (said "%s")%s' % (c['kind'], os.path.basename(c['image']), c['t0'], c['t1'],
                c['item']['start'], (' floating, %s, away %s' % (c['place'], c['away'])) if c['kind'] == 'photo' else ' full screen'))
        for h in P.gfx_heads:
            log('     header "%s" %.2f-%.2fs: one line %dpx, %s%s%s' % (
                h['headline'], h['t0'], h['t1'], h['hem'], h.get('mode'),
                ' %s' % h['geom']['align'] if h.get('mode') == 'corner' else '', ' FLAGGED' if h.get('fail') else ''))
        for m in P.gfx_log:
            log('     ' + m)
        for tp, onoff, why in getattr(P, 'hdr_decisions', []) or []:
            log('     header decision "%s": %s - %s' % (tp, onoff, why))
    # pre-render self-check + fixes
    for attempt in range(3):
        checks = self_check(P)
        bad = [c for c in checks if not c[0]]
        if not bad:
            break
        log('    self-check found %d problem(s) - re-planning:' % len(bad))
        for _, msg in bad:
            log('      x ' + msg)
        for c in P.caps:
            if any(rect_hit(c['box_rect'], f) for _, f in c['faces']):
                for z in P.zones:
                    if z['t0'] < c['t1'] and z['t1'] > c['t0'] and z['z'] > 1.0:
                        z['z'], z['level'] = 1.0, 'WIDE'
        refresh_crops(P)
        solve_headroom(P)
        if P.gfx_on:
            gfx_prepare_layout(P)
            gfx_after_layout(P)
        place_visuals(P)
        for c in P.caps:
            place_caption(P, c)
        plan_bubbles(P)

    if getattr(P, 'gfx_on', False) and P.exps:              # v9 C: auto layout of every explainer
        v9_layout(P, upright)
        log('[8c] explainers (v9): %d shown' % len(P.exps))
        for ex in P.exps:
            log('     %s %.2f-%.2fs %s, text %d px, %s%s; parts %s' % (
                ex['name'], ex['t0'], ex['t1'], ex['posture'], ex['em'], ex['where'],
                ' (header steps back)' if ex['yield'] else '',
                ', '.join('%.2fs' % q['t'] for q in ex['parts'])))
        for it, why in P.exp_skipped:
            log('     NOT SHOWN %s "%s": %s' % (it['type'], it.get('start'), why))
        for m_ in P.exp_log:
            log('     ' + m_)
    if getattr(P, 'exp_on', False) and P.words:             # v9b person effects (sticker, name tag, pointer)
        v9b_plan_person_fx(P)
        v9b_layout_nametag(P)
        log('[8d] person effects: sticker %s; name tag %s; %s' % (
            P.sticker['where'] if P.sticker else 'off (selfie close-up)',
            ('%.1f-%.1fs at %s' % (P.nametag['t0'], P.nametag['t1'], [round(v) for v in P.nametag['rect']]))
            if P.nametag and P.nametag.get('rect') else 'off', P.pointer_note))
    else:
        P.sticker, P.nametag, P.pointer_note = None, None, ''
    plan_transitions(P)                                     # v7
    plan_impacts(P)
    log('[9] transitions: ' + ('; '.join('%.2fs %s %df (%s)' % (tr['t'], tr['type'], tr['D'], tr['why'])
                                         for tr in P.transitions) or 'none'))
    log('    impacts: ' + ('; '.join('%.2fs %s' % (im['t'], im['why']) for im in P.impacts) or 'none'))

    # RENDER
    P.preview = None
    if args.preview:                                                    # v8g: 540p preview of a few seconds
        rr = []
        for part in args.preview.split(','):
            part = part.strip()
            if part == 'end':
                rr.append((P.tl.dur - 0.25, 1e9))
            elif '-' in part:
                a_, b_ = part.split('-', 1)
                rr.append((float(a_), float(b_)))
        P.preview = rr
        P.preview_dir = os.path.join(outdir, stem_ + '_preview_frames')
        if os.path.isdir(P.preview_dir):
            shutil.rmtree(P.preview_dir, ignore_errors=True)
        stats = dict(frames=0, hb_vis=[], hb_letters=[], hb_worst=[], vis_rects=[], cap_frames=0, cover=0.0,
                     bub_rects=[], icon_in_broll=[], broll_frames=0, gfx=[])
        P.card_t0 = P.tl.dur
        pvid = os.path.join(outdir, stem_ + '_preview540.mp4')
        t_r = time.time()
        render(P, upright, pvid, stats)
        P.total = P.card_t0_real + END_DUR
        write_layout_report(P, stats, os.path.join(outdir, stem_ + '_preview_report.json'))
        json.dump(dict(tabs=[(round(t, 3), [round(v) for v in r]) for t, r in stats.get('tab_draw', [])],
                       gfx=[(round(t, 3), k, [round(v) for v in r], n) for t, k, r, n in stats['gfx']
                            if k in ('card', 'card-move', 'pointer')]),
                  open(os.path.join(outdir, stem_ + '_preview_frames.json'), 'w'))   # v8h: per-frame overlay boxes
        log('[preview] %s (%.0fs) + frames in %s' % (pvid, time.time() - t_r, P.preview_dir))
        if getattr(P, 'sb_rows', None):                                  # v9: the resolved storyboard
            sbp = os.path.join(outdir, stem_ + '_storyboard.md')
            v9_storyboard_md(P, P.sb_rows, sbp)
            log('    storyboard -> %s' % sbp)
            v9b_cover(P, upright, outdir, stem_)
            v9_checks(P, stats, lambda ok_, msg_: log('    [%s] %s' % ('PASS' if ok_ else 'FAIL', msg_)), log, sbp)
            v9b_checks(P, stats, lambda ok_, msg_: log('    [%s] %s' % ('PASS' if ok_ else 'FAIL', msg_)), log)
        json.dump([dict(name=ex['name'], t0=round(ex['t0'], 3), t1=round(ex['t1'], 3), em=ex['em'], where=ex['where'],
                        rect=[round(v) for v in ex['rect']], parts=[(q.get('text'), round(q['t'], 3),
                                                                     round(q['t_word'], 3)) for q in ex['parts']])
                   for ex in getattr(P, 'exps', [])], open(os.path.join(outdir, stem_ + '_preview_explainers.json'), 'w'),
                  indent=1)
        ovl = [(round(t, 2), i, hp) for t, i, r, hp in stats.get('exp', []) if hp]
        log('    explainer frames rendered: %d, frames touching his head: %d %s' % (len(stats.get('exp', [])), len(ovl),
                                                                                  ovl[:5]))
        hr = stats.get('hdr_read', [])
        for hd in P.gfx_heads:
            rr_ = [x for x in hr if x[1] == hd['headline'] and hd['t0'] <= x[0] < hd['t1']]
            log('    header "%s" %.2f-%.2fs %s %dpx: %d settled frames rendered, worst %.0f%% letters hidden, '
                'all words readable in %d/%d' % (hd['headline'], hd['t0'], hd['t1'], hd['mode'], hd['hem'], len(rr_),
                                                 100 * max([x[4] for x in rr_], default=0), sum(x[5] for x in rr_),
                                                 len(rr_)))
        return
    vid = os.path.join(work, 'video.mp4')
    wav = os.path.join(work, 'mix.wav')
    t_r = time.time()
    state_p = os.path.join(work, 'render_state_%s.pkl' % stem_)
    attempts = range(1, 3)
    recheck = False
    if args.recheck and os.path.exists(state_p) and os.path.exists(final):
        import pickle
        st_ = pickle.load(open(state_p, 'rb'))
        P, stats, lufs, render_s = st_['P'], st_['stats'], st_['lufs'], st_['render_s']
        opt = P.opt
        attempts, recheck = range(0), True
        log('    --recheck: every check re-run on the existing render %s (no new render)' % os.path.basename(final))
    for attempt in attempts:
        stats = dict(frames=0, hb_vis=[], hb_letters=[], hb_worst=[], vis_rects=[], cap_frames=0, cover=0.0,
                     bub_rects=[], icon_in_broll=[], broll_frames=0, gfx=[])
        P.card_t0 = P.tl.dur
        render(P, upright, vid, stats)
        P.card_t0 = P.card_t0_real
        lufs = build_audio(P, wav48, wav, work, stats)
        mux(vid, wav, final, P.total)
        problems = [] if P.only is not None else post_render_check(P, final)
        if problems and attempt < 2:
            log('    rendered-frame check found %d problem(s) - fixing and re-rendering' % len(problems))
            for kind, i, fb in problems:
                if kind == 'caption':
                    place_caption(P, P.caps[i], extra_drop=max(0, fb + 40 - P.caps[i]['box_rect'][1]))
                else:
                    P.visuals.pop(i)
            plan_bubbles(P)
            P.capcache = {}
            continue
        break
    if not recheck:
        render_s = time.time() - t_r
        try:                                                            # v9: keep the state for --recheck
            import pickle
            bl_ = P.blitter
            pickle.dump(dict(P=P, stats=stats, lufs=lufs, render_s=render_s), open(state_p, 'wb'))
        except Exception as e_:
            log('    (render state not saved: %s)' % str(e_)[:100])

    # 12 SELF-CHECK REPORT
    oi = probe(final)
    log('\n[12] SELF-CHECK')
    log('    type detected: %s' % P.ctype)
    log('    duration: before %.2fs -> after %.2fs (speech %.2fs + end card %.1fs)' % (dur, oi['dur'], P.card_t0,
                                                                                    END_DUR))
    log('    cuts: %d (pauses/breaths > %.2fs removed, %.2fs padding, %dms audio fades); dropped words: %d'
        % (P.n_cuts, MIN_PAUSE, PAD, AFADE * 1000, len(drop)))
    ok_all = True

    log_lines = []

    def line(ok, msg):
        nonlocal ok_all
        ok_all &= bool(ok)
        log_lines.append((bool(ok), msg))
        log('    [%s] %s' % ('PASS' if ok else 'FAIL', msg))

    P.lufs = lufs
    line(lufs is not None and abs(lufs - (-14)) <= 1.0, 'loudness %.1f LUFS (target -14)' % (lufs or 0))
    for ok, msg in checks:
        line(ok, msg)
    line(P.last_complete, 'last sentence complete: "%s"' % (' '.join(P.words[k]['w'] for k in P.sents[-1])
                                                           if P.sents else ''))
    if P.hb:
        v, lr, wl = stats['hb_vis'], stats['hb_letters'], stats['hb_worst']
        line(v and min(v) >= 0.60, 'text behind head "%s": pixels readable min %d%% / mean %d%% over %d frames (>= 60%%)'
             % (P.hb['text'], round(100 * min(v)) if v else 0, round(100 * np.mean(v)) if v else 0, len(v)))
        line(lr and min(lr) >= 0.80, 'text behind head: letters readable (>= 60%% of the letter visible) min %d%% '
             '(>= 80%%); worst single letter %d%% visible' % (round(100 * min(lr)) if lr else 0,
                                                            round(100 * min(wl)) if wl else 0))
        hf = stats['hook_flicker']
        line(hf and max(hf) < 0.035, 'mask flicker (hook): mean %.4f, max %.4f mask change per frame (< 0.035)'
             % (np.mean(hf) if hf else 0, max(hf) if hf else 0))
    elif P.hook_on:
        log('    [INFO] hook shown as a box%s' % ((' - ' + P.hb_note) if P.hb_note else ''))
    fl = stats['flicker']
    if fl:
        line(np.percentile(fl, 95) < 0.035, 'mask flicker (whole reel, %s): mean %.4f, p95 %.4f (< 0.035)'
             % (P.seg_kind, float(np.mean(fl)), float(np.percentile(fl, 95))))
    # visuals vs face, every frame
    vgap, capx, bwx, hkx = 1e9, [], [], []
    hook_r = P.hb['rect'] if P.hb else (P.hookbox['rect'] if (P.hook_on and P.hookbox) else None)
    for t, u, gi in stats['vis_rects']:
        f = face_out(P, t)
        if f:
            fb = (f[0], head_top(f), f[2], f[3])
            dx = max(fb[0] - u[2], u[0] - fb[2], 0)
            dy = max(fb[1] - u[3], u[1] - fb[3], 0)
            vgap = min(vgap, math.hypot(dx, dy) if (dx or dy) else -1)
        for c in P.caps:
            if c['t0'] <= t < c['t1'] and not any(b['t0'] <= t < b['t1'] for b in P.bigwords) and rect_hit(u, c['box_rect']):
                capx.append((round(t, 2), c['text']))
        for b in P.bigwords:
            if b['t0'] <= t < b['t1'] and rect_hit(u, b['rect']):
                bwx.append((round(t, 2), b['text']))
        if hook_r and P.hook_t0 <= t < P.hook_t1 and rect_hit(u, hook_r):
            hkx.append(round(t, 2))
    if stats['vis_rects']:
        line(vgap >= 15, 'spoken visuals never touch the face: closest %dpx from the head (every frame, motion included)'
             % vgap)
        line(not capx and not bwx and not hkx, 'spoken visuals never overlap a caption, the hook or a big word '
             '(every frame)%s' % ('' if not (capx or bwx or hkx) else ': %s %s %s' % (capx[:3], bwx[:3], hkx[:3])))
    fpsf_ = float(P.fps)
    sh = [z for z in P.zones if z['shift'] > 0.5 and z['t1'] > P.hook_t1 + 0.05]
    if P.hook_on:
        jumps = []
        for k in range(1, HOOK_EASE + 2):
            ta, tb = P.hook_t1 + (k - 2) / fpsf_, P.hook_t1 + (k - 1) / fpsf_
            fa_, fb_ = face_out(P, ta), face_out(P, tb)
            if fa_ and fb_:
                jumps.append(abs(fb_[1] - fa_[1]))
        line(jumps and max(jumps) < 60, 'end of hook (%.1fs): reframing glides over %d frames, biggest step %dpx per frame '
             '(no hard cut)' % (P.hook_t1, HOOK_EASE, max(jumps) if jumps else -1))
    line(not sh, 'no blurred band: Umesh is never moved down for a visual (headroom only under the hook title, '
         '0-%.1fs)' % P.hook_t1 if P.hook_on else 'no blurred band')
    if P.hook_on and not getattr(P, 'kh_on', False):
        line(stats['cover'] >= 0.999, 'frame 0.00s = cover: hook title fully visible from the first frame (alpha %.2f)'
             % stats['cover'])
    card_done = max(st + du for _, st, du, _ in END_ANIM) if opt.end_anim else 0.0
    line(END_DUR - card_done >= 2.0 - 1e-6, 'end card complete from %.2fs and held %.1fs (>= 2.0 s)'
         % (P.card_t0 + card_done, END_DUR - card_done))
    caps_ok = all(ok for ok, msg in checks if msg.startswith('caption') and 'face' in msg)
    line(caps_ok, 'captions never on the face (%d captions, overshoot included)' % len(P.caps))
    if P.shots and P.broll:                                                  # v6 B-roll checks
        log('    B-ROLL TABLE (time, spoken word, shot shown, allowed labels):')
        log('      %-13s %-26s %-20s %-6s %-18s %s' % ('time', 'word', 'shot label', 'score', 'allowed', 'match'))
        for b in P.broll:
            ok = b['label'] in b['allowed']
            log('      %5.2f-%5.2fs %-26s #%02d %-16s %-6s %-18s %s' % (
                b['t0'], b['t1'], '"%s" @%.2fs' % (b['word'], b['t']), b['shot']['id'], b['label'],
                '%.1f' % b['shot'].get('score10', b['shot'].get('score', 0)), '/'.join(b['allowed']),
                'OK' if ok else 'WRONG ROOM'))
        for b in P.broll:
            line(b['label'] in b['allowed'] and b['shot']['use'],
                 'B-roll "%s" -> shot #%02d labelled %s (allowed: %s; usable shot, no text/logo)'
                 % (b['word'], b['shot']['id'], b['label'], '/'.join(b['allowed'])))
            line(BR_MIN - 1e-6 <= b['t1'] - b['t0'] <= BR_MAX + 1e-6 and abs(b['t0'] - b['t']) <= 0.2 + 1e-6,
                 'B-roll "%s" %.2f-%.2fs: %.2fs long (1.5-3 s), starts %+.2fs from the word, shot at %d%% speed'
                 % (b['word'], b['t0'], b['t1'], b['t1'] - b['t0'], b['t0'] - b['t'], round(100 * b['speed'])))
            hit = [f[2] for f in P.broll_forb if b['t0'] < f[1] and b['t1'] > f[0]]
            line(not hit and b['t1'] <= P.card_t0 + 1e-6,
                 'B-roll "%s" not in the hook (0-%.1fs), key line, call to action or end card (from %.2fs)%s'
                 % (b['word'], P.hook_t1, P.card_t0, (': in ' + ', '.join(hit)) if hit else ''))
        st = [b['t0'] for b in P.broll]
        gaps = [b2['t0'] - b1['t1'] for b1, b2 in zip(P.broll[:-1], P.broll[1:])]
        line(all(y - x >= BR_EVERY - 1e-6 for x, y in zip(st[:-1], st[1:])) and all(g >= BR_GAP - 1e-6 for g in gaps),
             'B-roll at most one every %.0f s (starts %s; full-screen Umesh between them %s)'
             % (BR_EVERY, ', '.join('%.2f' % x for x in st), ', '.join('%.1fs' % g for g in gaps) or '-'))
        br_rects = [r for _, r, _ in stats['bub_rects'] if r]
        capx = []
        for t, r, bi in stats['bub_rects']:
            for c in P.caps:
                if r and c['t0'] <= t < c['t1'] and rect_hit(r, c['box_rect']):
                    capx.append((round(t, 2), c['text']))
        lowest = max([r[3] for r in br_rects], default=0)
        line(not capx, 'bubble never covers a caption (%d frames checked, pop-in included; bubble bottom <= %dpx, '
             'caption tops >= %dpx)%s' % (len(stats['bub_rects']), lowest,
                                          min([c['box_rect'][1] for c in P.caps if broll_overlaps(P, c['t0'], c['t1'])],
                                              default=0), (': ' + str(capx[:3])) if capx else ''))
        line(abs(BUB_D / float(W) - 0.32) < 0.01 and all(r[0] >= 0 and r[1] >= TOP_SAFE for r in br_rects),
             'bubble %dpx = %d%% of the width + %dpx white ring, bottom-left (x %d-%dpx), inside the frame'
             % (BUB_D, round(100 * BUB_D / W), BUB_RING, min(r[0] for r in br_rects), max(r[2] for r in br_rects)))
        line(not stats['icon_in_broll'], 'no icon or big word during a B-roll (every frame)%s'
             % ((': ' + str(stats['icon_in_broll'][:5])) if stats['icon_in_broll'] else ''))
        fd = FaceDet((320, 320))
        seen, tot = 0, 0
        for b in P.broll:
            cx, cy = b['bub']
            R_ = BUB_D / 2 + BUB_RING
            for u in (0.4, 0.5, 0.65, 0.8):
                tt = b['t0'] + (b['t1'] - b['t0']) * u
                fr = grab(final, tt, (W, H))
                if fr is None:
                    continue
                tot += 1
                crop = fr[int(cy - R_):int(cy + R_), int(cx - R_):int(cx + R_)]
                f = fd.detect(cv2.resize(crop, (320, 320)))
                if f and f.get('lm'):
                    mx = [(p[0] * 320 / W, p[1] * 320 / H) for p in f['lm'][3:5]]
                    if all(math.hypot(x - 160, y - 160) < 150 for x, y in mx):
                        seen += 1
        line(tot and seen >= 0.75 * tot, 'bubble shows his face with the mouth inside the circle in %d of %d sampled '
             'B-roll frames (rendered video re-scanned)' % (seen, tot))
        bf = stats.get('bub_flicker', [])
        if bf:
            line(np.percentile(bf, 95) < 0.035, 'bubble mask flicker: p95 %.4f (< 0.035)' % float(np.percentile(bf, 95)))
    elif P.shots:
        log('    [INFO] footage given but no B-roll used (%s)' % ('walkthrough clip' if P.ctype == 'WALKTHROUGH'
                                                                  else 'no spoken word matched a usable shot'))
    if P.opt.sfx:
        sp, vp = stats['sfx_peak'], stats['voice_peak']
        line(sp is not None and sp <= vp - 12, 'SFX peak %.1f dBFS vs voice peak %.1f dBFS (%.1f dB under; RMS set %d dB '
             'under speech)' % (sp or -99, vp, vp - (sp or -99), SFX_UNDER))
        worst = max([r[4] for r in stats['sfx']], default=-99)
        line(worst <= -14.9, 'SFX never cover a word: loudest SFX/voice during words %.1f dB (<= -15)' % worst)
    v7_checks(P, final, stats, line, log)
    v8_checks(P, final, stats, line, log)
    P.verify = None
    if not args.no_verify:                                              # v8g: the FINAL render, frame by frame
        log('    --- v8g FINAL RENDER CHECK ---')
        fails, sheets = verify_final(P, final, stats, outdir, stem_, line, log)
        wc = word_check(P, final, args.whisper)
        line(not wc['cut_inside'] and all(k_ for _, _, k_ in wc['unheard']),
             'FINAL reel re-transcribed: %d of %d kept words heard again in order; every kept word\'s sound is whole in '
             'the edit (no cut inside a word)%s' % (wc['found'], wc['ref_tokens'], (
                 '; heard differently the 2nd time (sound kept): ' + ', '.join('"%s" @%.2fs' % (w_, t_) for w_, t_, _ in
                                                                              wc['unheard'])) if wc['unheard'] else ''))
        log('    [INFO] final transcript: ' + wc['final_transcript'])
        P.verify = dict(fails=fails, sheets=sheets, words=wc)
        ck = P.checklist                                                # v8h: the delivery checklist
        ck['face'] = (not (fails['card_face'] or fails['tab_face'] or fails['cap_face'] or fails['pointer_face'] or
                           fails['hdr_face']), 'cards / tabs / captions / pointer / headers vs his face, re-detected')
        ck['zones'] = (not (fails['card_zone'] or fails['cap_zone'] or fails['hdr_top'] or fails['end']),
                       'top 8 %, bottom 15 %, right 12 % at 45-85 %')
        ck['cards_width'] = (not fails['card_width'], 'in place %s' % (
            '%.1f-%.1f %%' % (min(P.card_widths), max(P.card_widths)) if getattr(P, 'card_widths', None) else 'no photos'))
        sw_ = max([r[4] for r in stats.get('sfx', [])], default=-99)
        ok_ws = not wc['cut_inside'] and all(k_ for _, _, k_ in wc['unheard']) and sw_ <= -14.9
        line(ok_ws, 'FINAL: every spoken word present, and no sound effect covers a word (loudest effect during a '
             'word %.1f dB under his voice)' % -sw_)
        ck['words_sfx'] = (ok_ws, '%d sounds; during words the loudest is %.1f dB under his voice' % (
            len(stats.get('sfx', [])), -sw_))
        for k_, t_, what_, pk_, wr_ in stats.get('sfx', []):
            log('    [INFO] sound %-6s at %5.2fs on %s (peak %.1f dBFS, %s)' % (
                k_, t_, what_, pk_, ('%.1f dB under his voice during words' % -wr_) if wr_ > -98 else 'in a pause'))
        ck['words'] = (not wc['cut_inside'] and all(k_ for _, _, k_ in wc['unheard']),
                       '%d/%d heard again, all kept words whole in the edit' % (wc['found'], wc['ref_tokens']))
        ck['lufs'] = (P.lufs is not None and abs(P.lufs + 14) <= 1.0, '%.1f LUFS' % (P.lufs or 0))
        ck['end_card'] = (not fails['end'], 'bar right edge %d px, logo below his chin' %
                          (getattr(P, 'card_rects', {}) or {}).get('bar', (0, 0, 0, 0))[2])
        rep_ = write_layout_report(P, stats, os.path.join(outdir, stem_ + '_layout.json'))
        json.dump(dict(fails=fails, words=wc, sheets=[os.path.basename(x) for x in sheets]),
                  open(os.path.join(outdir, stem_ + '_verify.json'), 'w'), indent=1, default=str)
    if getattr(P, 'exp_on', False):                                     # v9 + v9b checklist lines
        v9b_cover(P, upright, outdir, stem_)
        v9_checks(P, stats, line, log, os.path.join(outdir, stem_ + '_storyboard.md'))
        v9b_checks(P, stats, line, log)
    bl = P.blitter
    line(not bl.top_hits, 'nothing in the top %dpx except the progress bar, headers and explainers (they keep '
         'the Instagram top 8 %%) (topmost other overlay pixel y=%d)' % (TOP_SAFE, bl.min_y if bl.min_y < 1e8 else -1))
    pr = post_render_check(P, final)
    line(not pr, 'rendered frames re-scanned for faces: %s' % ('no text on the face' if not pr else pr))
    rc = P.card_rects
    clean = all(not rect_hit(rc[a], rc[b]) for a, b in (('brand', 'tagline'), ('tagline', 'headshot'),
                                                         ('brand', 'headshot')))
    clean &= all(0 <= r[0] and r[2] <= W and r[3] <= CAP_MAX_Y for r in rc.values())
    line(clean, 'end card %s: %.2f-%.2fs, elements inside frame, above 85%%, not overlapping, no captions'
         % ('animated' if opt.end_anim else 'static', P.card_t0, P.total))
    line(render_s < 600, 'render time %.0fs for %.1fs of video (< 10 min)' % (render_s, oi['dur']))
    if getattr(P, 'checklist', None) is not None:                         # v9c: log lines into the checklist
        P.checklist['render_time'] = (render_s < 600, '%.0f s for %.1f s of video (< 600 s, wall clock of the one '
                                                     'full render)' % (render_s, oi['dur']))
        bad_ = [m_ for o_, m_ in log_lines if not o_]
        P.checklist['log_lines'] = (not bad_, '%d check lines in the log, %d FAIL%s' % (
            len(log_lines), len(bad_), (': ' + ' | '.join(m_[:160] for m_ in bad_)) if bad_ else ''))
    log('    output: %s  %dx%d  %.2fs  H.264 CRF18 + AAC 192k' % (os.path.basename(final), W, H, oi['dur']))
    log('    ALL CHECKS ' + ('PASSED' if ok_all else 'NOT ALL PASSED - see above'))
    if getattr(P, 'checklist', None) is not None and P.verify is not None:   # v8h: delivery checklist (JSON)
        P.checklist['all_checks'] = (bool(ok_all), 'ALL CHECKS PASSED' if ok_all else 'see the log')
        json.dump({k: dict(result='PASS' if v[0] else 'FAIL', detail=v[1]) for k, v in P.checklist.items()},
                  open(os.path.join(outdir, stem_ + '_checklist.json'), 'w'), indent=1)
    log('\n    SPOKEN VISUALS (word spoken at, label fully readable at, shown until, icon, label):')
    for g in P.visuals:
        c = g['chips'][0]
        log('      spoken %5.2fs  readable %5.2fs (%+.2fs)  until %5.2fs  "%s"  ->  %s%s  "%s"  [%s%s]' % (
            c['t'], g['t0'] + LABEL_F / fpsf_, g['t0'] + LABEL_F / fpsf_ - c['t'], g['t1'], c['word'],
            'PHOTO ' if g.get('photo') else '', c['icon'], c['label'],
            g.get('mode', 'photo card'), ', cross-fade' if g.get('xfade') else ''))
    for b in P.bigwords:
        log('      spoken %5.2fs  shown %5.2f-%5.2fs  "%s"  ->  BIG WORD' % (b['t0'] + 0.05, b['t0'], b['t1'], b['text']))
    if args.checks:
        paths, sheet = export_checks(P, final, outdir, stem_, stats)
        if P.gfx_on:
            paths += export_v8_checks(P, final, outdir, stem_)
        log('    check frames: ' + ', '.join('%s @%.2fs' % (n, t) for n, t, _ in paths))
    json.dump(dict(version=VERSION, type=P.ctype, metrics=m, transcript=P.transcript, dropped=[(words[i]['w'], r) for i, r in drop],
                   cuts=P.n_cuts, duration_in=dur, duration_out=oi['dur'], lufs=lufs,
                   hook=(P.hb['text'] if P.hb else (P.hookbox['text'] if P.hookbox else None)),
                   big_words=[(b['text'], round(b['t0'], 2)) for b in P.bigwords],
                   visuals=[(round(g['t0'], 2), round(g['t1'], 2), round(g['chips'][0]['t'], 2), g['chips'][0]['word'],
                             g['chips'][0]['icon'], g['chips'][0]['label']) for g in P.visuals],
                   zones=[(round(z['t0'], 2), round(z['t1'], 2), z['level'], z['z'], z['shift']) for z in P.zones],
                   broll=[dict(t0=round(b['t0'], 2), t1=round(b['t1'], 2), word=b['word'], said=round(b['t'], 2),
                               shot=b['shot']['id'], label=b['label'], allowed=b['allowed'],
                               speed=round(b['speed'], 2)) for b in P.broll],
                   icon_moves=P.icon_moves,
                   transitions=[(round(tr['t'], 2), tr['type'], tr['why']) for tr in P.transitions],
                   impacts=[(round(im['t'], 2), im['why']) for im in P.impacts], pace_added=P.pace_added,
                   graphics=dict(headers=[(round(h['t0'], 2), round(h['t1'], 2), h['kicker'], h['headline'], h.get('icon'))
                                          for h in P.gfx_heads],
                                 cards=[(round(c['t0'], 2), round(c['t1'], 2), c['kind'], os.path.basename(c['image']))
                                        for c in P.gfx_cards]) if P.gfx_on else None,
                   shot_scores=[dict(id=s['id'], label=s['label'], score=s.get('score10'), q=s.get('q'),
                                     kind=s.get('kind'), pan_dir=s.get('pan_dir')) for s in P.shots]),
              open(os.path.join(outdir, stem_ + '_NR_report.json'), 'w'), indent=1)
    if not args.keep_work:
        shutil.rmtree(work, ignore_errors=True)
    log('done in %.0fs -> %s' % (time.time() - t_start, final))


if __name__ == '__main__':
    main()
