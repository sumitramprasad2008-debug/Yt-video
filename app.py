import os
from pathlib import Path
from yt_dlp import YoutubeDL
import gradio as gr

OUTPUT_DIR = Path("downloads")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def download_video(url: str):
    url = (url or "").strip()
    if not url:
        return None, "Please paste a valid YouTube or Instagram video URL."

    ydl_opts = {
        "format": "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
        "merge_output_format": "mp4",
        "outtmpl": str(OUTPUT_DIR / "%(extractor)s - %(title).80s [%(id)s].%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)

            # Ensure .mp4 extension if merged
            mp4_path = Path(filepath).with_suffix(".mp4")
            final_path = str(mp4_path if mp4_path.exists() else filepath)

        title = info.get("title", "Downloaded Video")
        return final_path, f"Downloaded: {title}"
    except Exception as e:
        return None, f"Download failed: {e}"


with gr.Blocks(title="1-Click Video Downloader") as demo:
    gr.Markdown("# 1-Click YouTube & Instagram Downloader")
    gr.Markdown("Paste a video or reel link and click **Download**.")

    with gr.Row():
        url_input = gr.Textbox(
            label="Video URL",
            placeholder="https://www.youtube.com/watch?v=... or https://www.instagram.com/reel/...",
            scale=4,
        )
        download_btn = gr.Button("Download", variant="primary", scale=1)

    status_box = gr.Textbox(label="Status", interactive=False)
    video_output = gr.Video(label="Preview & Download")

    download_btn.click(
        fn=download_video,
        inputs=url_input,
        outputs=[video_output, status_box],
    )

if __name__ == "__main__":
    port = int(os.getenv("PORT", "7860"))
    demo.launch(server_name="0.0.0.0", server_port=port)
  
