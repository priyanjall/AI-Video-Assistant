import os
from pydub import AudioSegment
import imageio_ffmpeg


AUDIO_DIR = "downloads/audio"

os.makedirs(AUDIO_DIR, exist_ok=True)

# Use the FFmpeg bundled with imageio-ffmpeg
AudioSegment.converter = imageio_ffmpeg.get_ffmpeg_exe()


def extract_audio(video_path: str) -> str:
    """
    Extract audio from a video and save it as a 16 kHz mono WAV file.
    """

    base_name = os.path.splitext(os.path.basename(video_path))[0]
    audio_path = os.path.join(AUDIO_DIR, f"{base_name}.wav")

    audio = AudioSegment.from_file(video_path)

    # Optimize audio for speech recognition
    audio = audio.set_channels(1)
    audio = audio.set_frame_rate(16000)

    audio.export(audio_path, format="wav")

    return audio_path