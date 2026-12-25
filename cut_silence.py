import argparse
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Automatically cut silence from a video and export a timeline XML."
    )
    parser.add_argument("video", help="Path to the input video file (e.g., raw.mp4)")
    parser.add_argument(
        "--editor",
        choices=["premiere", "resolve", "final-cut-pro", "kdenlive"],
        default="premiere",
        help="Target video editor timeline format (default: premiere)",
    )
    parser.add_argument(
        "--threshold",
        default="0.04",
        help="Audio loudness threshold for silence detection (default: 0.04)",
    )
    parser.add_argument(
        "--margin",
        default="0.2sec",
        help="Padding kept around speech so cuts feel natural (default: 0.2sec)",
    )
    args = parser.parse_args()

    video_path = Path(args.video)
    if not video_path.exists():
        print(f"Error: File not found -> {video_path}")
        sys.exit(1)

    cmd = [
        "auto-editor",
        str(video_path),
        "--edit", f"audio:threshold={args.threshold}",
        "--margin", args.margin,
        "--export", args.editor,
    ]

    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print("Done! Import the generated XML file into your video editor.")


if __name__ == "__main__":
    main()