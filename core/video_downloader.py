import os
import yt_dlp
import imageio_ffmpeg


DOWNLOAD_DIR = "downloads"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_video(url: str) -> dict:
    """
    Download a YouTube video and return basic information about it.
    """

    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

    ydl_opts = {
        "format": "bestvideo[height<=720]+bestaudio/best[height<=720]",
        "outtmpl": os.path.join(DOWNLOAD_DIR, "%(id)s.%(ext)s"),
        "merge_output_format": "mp4",
        "ffmpeg_location": ffmpeg_path,
        "quiet": False,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)

        video_id = info.get("id")
        title = info.get("title", "Unknown Title")
        duration = info.get("duration", 0)

        filename = ydl.prepare_filename(info)

        # yt-dlp may merge the final file into MP4
        base_name = os.path.splitext(filename)[0]
        final_path = base_name + ".mp4"

        if os.path.exists(final_path):
            filename = final_path

        return {
            "video_id": video_id,
            "title": title,
            "duration": duration,
            "path": filename,
        }