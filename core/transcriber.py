from faster_whisper import WhisperModel


MODEL_SIZE = "tiny"

model = WhisperModel(
    MODEL_SIZE,
    device="cpu",
    compute_type="int8"
)


def transcribe_audio(audio_path: str, language: str = None) -> dict:
    """
    Transcribe an audio file using Faster-Whisper.
    """

    segments, info = model.transcribe(
        audio_path,
        language=language,
        vad_filter=True
    )

    segments_list = list(segments)

    text = " ".join(
        segment.text.strip()
        for segment in segments_list
    )

    return {
        "text": text,
        "language": info.language,
        "duration": info.duration,
    } 