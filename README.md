# North Realty Reel Kit

`nr_edit.py` turns a raw clip from Umesh Patel (North Realty NT) into a finished 1080x1920 Instagram reel. The "North Realty Reels" Claude project uses it, following `nr_playbook.md`.

- No secrets live here.
- Network access is limited to:
  - the Montserrat font from google/fonts;
  - the DeepFilterNet 0.5.6 CLI, pinned by sha256;
  - `pip install` of the listed packages.
- `assets/` holds the suburb map: `darwin_palmerston_z13.png` (map tiles © OpenStreetMap contributors, openstreetmap.org/copyright) and `darwin_map.json` (suburb positions from OpenStreetMap Nominatim). It is never downloaded at run time, and the reel always shows the credit.
- The face and body models come from `Vibha-Ramprakash/claude-video-effects` at commit `60840acc`.
- Always run a pinned commit: `git checkout <sha>`. Never run the tip of `main` unseen.
