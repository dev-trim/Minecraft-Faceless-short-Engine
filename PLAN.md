# Clip-to-Minecraft Short: Project Plan

## Goal
Take a video clip, recreate its scene as a Minecraft-style animation, and play the clip's original audio over it.

## Pipeline
```
clip → audio → word timings ─┐
  └──→ shots + frames ───────┴→ shot notes → (review) → engine JSON → render
```

## Setup
Python (managed with uv), Node.js 24+, FFmpeg. New code goes in `scripts/clip/`.

## Phases
Tick a phase only when its "Done when" line is true.

- [ ] **0. Baseline.** Run the repo's demo (`demo/build_demo.py`)  (done).
  Done when: `McDemo` renders without black frames.
- [ ] **1. Manual prototype.** One 10 s clip, one location, 1–2 characters, shot notes and JSON written by hand.
  Done when: it renders with the clip's audio.
- [ ] **2. Input.** Extract audio for chosen start and end times.
  Done when: the WAV matches the chosen section.
- [ ] **3. Transcript.** Word timings with faster-whisper, in the repo's `words.json` format.
  Done when: timings line up by ear.
- [ ] **4. Shot detection.** Find cuts and save frames for each shot.
  Done when: cuts match the clip on 3 test clips.
- [ ] **5. Scene understanding.** A vision model drafts shot notes: place, characters, actions, camera.
  Done when: notes need only small manual fixes.
- [ ] **6. Scene generation.** Turn notes into set, plan and direction JSON, then validate and retry on errors.
  Done when: output passes the repo's checks.
- [ ] **7. One command.** Connect all steps, with a review pause after phase 5.
  Done when: a new clip goes to video with no code edits.

## Working rules
- Build one small block at a time.
- Test each file once it is finished.
- Do not upgrade the pinned npm packages.
- Keep Minecraft textures out of git.

## Open decisions
- Vision model: hosted API or local?
- Maximum clip length?
- Who owns the clips, and may their audio be reused?

## Known risks
- Phases 5 and 6 decide the video quality.
- The result is a retelling, limited to the engine's blocks, actions and cameras.
- The repo currently includes Mojang textures; remove them before sharing.

## Progress log
- Drafted `extract_audio.py` (whole clip only, not yet tested).
