# Auto-Cut-Dead-Air

It uses [`auto-editor`](https://github.com/WyattBlue/auto-editor) to automatically find silent parts in a video and export a timeline XML file you can drop straight into Premiere Pro, DaVinci Resolve, Final Cut Pro, or Kdenlive—no re-rendering needed.

## What you need
- Python 3
- FFmpeg (optional, but helpful for extra video formats)

## Setup
1. Clone this repo and open the folder:
   ```bash
   git clone [https://github.com/KiaraBiancaCampos/Auto-Cut-Dead-Air.git](https://github.com/KiaraBiancaCampos/Auto-Cut-Dead-Air.git)
   cd Auto-Cut-Dead-Air
   ```

2. Set up a virtual environment:
   ```powershell
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to use it
Just pass your video file and the editor you're using:

```bash
python cut_silence.py your_video.mp4 --editor resolve
```

### Flags you can tweak
- `--editor` — which editor format to export (`premiere`, `resolve`, `final-cut-pro`, or `kdenlive`). Defaults to `premiere`.
- `--threshold` — how sensitive the silence detection is (default is `0.04`). Lower it if it cuts off quiet words, or raise it if there's background noise.
- `--margin` — extra padding kept around speech so the cuts don't feel too abrupt (default is `0.2sec`).

Example with custom settings:
```bash
python cut_silence.py your_video.mp4 --editor premiere --threshold 0.05 --margin 0.15sec
```

## Opening the result
You'll get an `.xml` file right next to your original video. Just import it:

- **DaVinci Resolve:** File → Import → Timeline...
- **Premiere Pro:** File → Import...

*(Raw videos, `.xml` files, and `.venv/` are already in `.gitignore`, so nothing heavy gets pushed to GitHub.)*
