# North Realty Reel Kit

`nr_edit.py` turns a raw clip from Umesh Patel (North Realty NT) into a finished 1080x1920 Instagram reel. The "North Realty Reels" Claude project uses it, following `nr_playbook.md`.

- No secrets live here.
- Network access is limited to:
  - the Montserrat font from google/fonts;
  - the DeepFilterNet 0.5.6 CLI, pinned by sha256;
  - `pip install` of the listed packages.
- The face and body models come from `Vibha-Ramprakash/claude-video-effects` at commit `60840acc`.
- Always run a pinned commit: `git checkout <sha>`. Never run the tip of `main` unseen.
