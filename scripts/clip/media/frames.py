import subprocess
from pathlib import Path

def extract_frames(clip:str,slug:str,fps:int=4)->list[str]:
    "Extracts the frames from the clip"
    out=Path('projects')/slug/'frames'
    out.mkdir(exist_ok=True,parents=True)

    for old in out.glob("*.jpg"):
        old.unlink()

    subprocess.run(
        ["ffmpeg", "-y", "-i", clip, "-vf", f"fps={fps},scale=1280:-2",
         str(out / "%04d.jpg")],
        check=True,
    )
    return [str(p) for p in sorted(out.glob("*.jpg"))]
