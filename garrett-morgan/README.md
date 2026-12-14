# Garrett Morgan short: full build

Everything needed to make the 58.5 s Garrett Morgan short in full HD (1080x1920, 30 fps) and release it.
The workflow `.github/workflows/garrett-morgan-full-hd.yml` runs it; it starts only when you press **Run workflow**.

| Step | Job | What it does |
|---|---|---|
| 1 | voices | Makes each line with Cartesia (secret `CARTESIA_API_KEY`), then fits the lines into the story timing (`voice/fit.py`) |
| 2 | scene | Draws every character as PNG cards with mouths that follow the voices (`char/`), builds the 9 Blender scenes (`blend/`) |
| 3 | render | 20 jobs side by side, about 88 frames each, rendered in Blender Cycles at 1080x1920 and colour-graded (`post/grade.py`) |
| 4 | finish | Music and sound under the voices (`post/mix.py`), captions and MP4s (`post/assemble.py`), glitch check, release |

Change a voice in `voice/lines.json` (`voice_id`), or a line's words or start time, then run the workflow again.
The release holds the video with and without captions, 720x1280 phone copies, the voice MP3s and a contact sheet.
