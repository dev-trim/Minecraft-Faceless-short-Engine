import subprocess
import sys
from pathlib import Path

def extract_audio(clip: str, slug: str) -> Path:
    "Extracts the audio from the clip via ffmpeg"
    out = Path("projects") / slug / "audio" / "vo.wav"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-i", clip, "-vn", "-ar", "48000", str(out)],
        check=True,
    )
    return out

if __name__=='__main__':
    print(extract_audio(sys.argv[1], sys.argv[2]))