import json, shutil, subprocess, wave
from pathlib import Path

FPS = 30
# (start second, camera from, look at, fov); each shot ends where the next starts
SHOTS = [
    (0.0, [5, 4.5, -16], [-0.5, 1.5, 0], 45),    # whole island
    (5.5, [-1.5, 2.2, -9], [-1.5, 1, -2.5], 40),  # front three
    (9.0, [1.5, 4, -8], [0.5, 1, 1], 40),         # back two
    (12.8, [-6, 4, -13], [-0.5, 1, -0.5], 45),    # side view
]
JUMP_SHOTS = 1  # how many shots from the start have jumping

story = Path("public/mc-preview/skyblock-test")
src = Path("projects/skyblock-test/sets/skyblock.voxel.json")
voice = Path("projects/skyblock-test/audio/vo.wav")

subprocess.run(["node", "src/director/mc.ts", "mc-stage", str(src), "--out", str(story / "skyblock")], check=True)
(story / "skyblock/backdrop.json").write_text('{"mode": "void"}')

with wave.open(str(voice)) as w:
    end = round(w.getnframes() / w.getframerate() * FPS)
mobs = json.loads(src.read_text())["mobs"]
cuts = [round(s[0] * FPS) for s in SHOTS] + [end]
shots, plan_shots = {}, []
for n, (_, pos, look, fov) in enumerate(SHOTS):
    sid, start, stop = "ABCD"[n], cuts[n], cuts[n + 1]
    push = [p + (l - p) * 0.08 for p, l in zip(pos, look)]  # slow move towards the subject
    shots[sid] = {  # key frames ("f") count from the start of the shot
        "cam": [{"f": 0, "pos": pos, "look": look, "fov": fov},
                {"f": stop - start, "pos": push, "look": look, "fov": fov}],
        "mobs": {m["id"]: [{"f": 0, "at": m["at"], "facing": m["facing"]}] for m in mobs},
        "acts": {m["id"]: [{"f": 0, "kind": "panicJump", "len": stop - start, "every": 11 + i}]
                 for i, m in enumerate(mobs)} if n < JUMP_SHOTS else {},
    }
    plan_shots.append({"shotId": sid, "take": None, "startSec": start / FPS, "endSec": stop / FPS,
                       "startFrame": start, "endFrame": stop, "environmentId": "skyblock",
                       "charactersPresent": [], "narrationText": "",
                       "cameraDirectives": [{"id": "c" + sid, "startFrame": start, "endFrame": stop,
                                             "action": "camera.hold", "anchor": None, "params": {}, "sourceRefs": []}],
                       "animationEvents": [], "continuityState": [], "skipped": []})
plan = {"schemaVersion": "1.0.0", "kind": "AnimationPlan", "script": {"file": "", "sha256": ""}, "fps": FPS,
        "generatedBy": {"backend": "skill", "model": "manual"}, "shots": plan_shots}

out = story / "short"
out.mkdir(parents=True, exist_ok=True)
(out / "plan.json").write_text(json.dumps(plan, indent=1))
(out / "direction.json").write_text(json.dumps({"shots": shots}, indent=1))
shutil.copy(voice, out / "voice.wav")
print(f"wrote {out} ({end} frames)")