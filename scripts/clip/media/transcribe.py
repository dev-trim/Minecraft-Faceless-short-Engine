import os
import sys
from pathlib import Path

if os.name == "nt":
    for bin_dir in Path(sys.prefix, "Lib/site-packages/nvidia").glob("*/bin"):
        os.add_dll_directory(str(bin_dir))
        os.environ["PATH"] = f"{bin_dir}{os.pathsep}{os.environ['PATH']}"

from faster_whisper import WhisperModel


def transcribe(audio: str) -> list[dict]:
    "Audio transcription using whisper large"
    MODEL_DIR = Path(__file__).resolve().parents[3] / "models" / "whisper-large-v3-ct2"
    model = WhisperModel(str(MODEL_DIR), device="cuda", compute_type="float16")
    segments, _ = model.transcribe(
        audio, word_timestamps=True, condition_on_previous_text=False
    )
    return [
        {"start": w.start, "end": w.end, "text": w.word.strip()}
        for s in segments
        for w in s.words
    ]
