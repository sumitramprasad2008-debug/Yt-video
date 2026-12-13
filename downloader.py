import os
import sys
from pathlib import Path
from yt_dlp import YoutubeDL


def download_video(url: str, output_dir: str = "downloads") -> None:
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        # Best MP4 video + best audio merged into MP4 (works for YouTube & Instagram)
        "format": "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
        "merge_output_format": "mp4",
        "outtmpl": os.path.join(output_dir, "%(extractor)s - %(title).80s [%(id)s].%(ext)s"),
        "noplaylist": True,
        "quiet": False,
        "no_warnings": False,
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "video")
        print(f"\nDone: {title}")


if __name__ == "__main__":
    # Supports 1-click CLI/workflow argument: `python downloader.py "<URL>"`
    # Or falls back to VIDEO_URL environment variable / interactive prompt
    video_url = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.getenv("VIDEO_URL", "").strip()
    )

    if not video_url:
        video_url = input("Paste YouTube or Instagram video URL: ").strip()

    if not video_url:
        print("Error: No URL provided.", file=sys.stderr)
        sys.exit(1)

    download_video(video_url)
