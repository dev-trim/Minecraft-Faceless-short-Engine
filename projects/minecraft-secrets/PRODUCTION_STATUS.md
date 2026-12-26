# Production Status — Minecraft Secrets

Updated: 2026-12-18

## Autonomous completion checklist

- [x] Inspect project files, engine workflow, and current production status.
- [ ] Create, stage, and validate Cat Territory, Honey Tower, and Nether.
- [ ] Direct and render Shots 04–07; preserve approved framing for Shots 01–02.
- [ ] Generate and review complete storyboard previews.
- [ ] Align word timestamps to the existing voiceover; verify coverage and shot boundaries.
- [ ] Add sound design/music where usable recorded sources exist; mix and verify levels.
- [ ] Render full 30 fps draft and review it for scene, timing, and audio issues.
- [ ] Fix discovered problems and render final 1080×1920 60 fps MP4.
- [ ] Verify final duration, dimensions, frame rate, audio stream, and playback.

## Current production pass

- Audited the project files, available scripts, assets, audio, and existing configs.
- FFmpeg/ffprobe, Faster-Whisper, and unidecode are installed. Existing alignment workflow is available at `align_words.py`.
- Existing recorded SFX source folders and an audio cue plan are not present; the generic sound designer requires recorded source files.
- Ran `align_words.py`: Faster-Whisper recognized 165 words against the 167-word locked script. It directly aligned 38 words and interpolated 129; these timestamps are provisional and require review because interpolation dominates.
- `check_shotlist.py` passes timeline coverage. Existing autokey coverage passes framing for all shots but still assigns temporary environments to Shots 04–06. Warnings: Shot 02 has two SAFE_ZONE warnings and Shot 03 has one.
- Created and staged Cat Territory, Honey Tower, and Nether; added a simple quadruped Cat model. Nether bed is built from red/white wool blocks because `red_bed` is unsupported by the prop renderer. All three new voxel sets validate with 0 errors.
- Updated Shots 04–07 to dedicated environments/cameras; all seven shots auto-key and framing checks pass. Shot 04–06 environments now stage correctly. SAFE_ZONE warnings remain on 02–06.
- Synthesized original background score and scene SFX and mixed under the VO with music ducking: `out/minecraft-secrets/final/stems/mix.wav`.
- Found root cause: Remotion's bundled `ffprobe.exe` crashes (`3221225477`) while probing the staged voiceover. Copied system FFmpeg/ffprobe into `remotion-binaries/` and supplied that binaries directory to Remotion's `renderFrames` API. This bypasses Remotion encoding while preserving its composition renderer.
- Rendered all 3,242 native 1080×1920 60 fps JPEG frames to `out/minecraft-secrets/final/frames/`; encoded with standalone system FFmpeg and muxed the voice/music/SFX mix. Final output: `out/minecraft-secrets/final/minecraft-secrets-final.mp4`.
- Verified final MP4 with ffprobe: H.264, 1080×1920, 60/1 fps, 3,242 frames, 54.033 seconds, stereo AAC audio. Full decode to null completed without errors. Audio measured −20.48 LUFS integrated, −4.65 dBTP.
- Reviewed representative frames at 5, 12, 20, 27, 36, 45, and 52 seconds. Several are still visually weak: Shot 01 terrain masks much of the background, Shots 05–07 do not yet clearly depict the requested actions, and no full-length human playback review has been completed. No 30 fps draft was produced separately.

## Shot 03 — Enderman and Carved Pumpkin

- Implemented an Enderman mob model in the existing block-geometry renderer, using the extracted vanilla Enderman skin and eye textures.
- Model uses a 64×32 skin, elongated 2×20 arms and legs, the humanoid head/body pose rig, and the eye overlay slot. It is scaled to 2.9 blocks tall.
- Added a restrained idle sway and slow head drift. Normal look-at and humanoid movement remain supported by the shared mob pose system.
- Registered Enderman as a built mob and restaged Dark Forest. Validation: 0 errors; one `MANIFEST_VERSION` warning because the set declares `mcVersion: any`.
- Preserved the Dark Forest layout and `enderman-reveal` camera. Did not modify Shot 01 or Shot 02.
- Rendered and visually inspected Shot 03 start/end frames: `out/minecraft-secrets/storyboard/03_a.png` and `03_z.png`. Both show Steve facing the tall, dark Enderman; purple pixel eyes and long limbs are visible. Camera framing is preserved.

## Remaining blockers and warnings

- Renderer still logs 404 requests for `backdrop.json` for Plains, Forest Clearing, and Dark Forest. The shots render, but backdrop assets/configuration are absent at the requested locations; investigate staging/backdrop expectations before the full render.
- Three.js/ANGLE logs a gradient-in-loop shader warning during still rendering. It did not prevent frames from rendering or produce a visible defect in Shot 03 review.
- Shot 03 autokey staging reports one `SAFE_ZONE` warning, while the framing check passes. Review subtitle-safe margins during draft review.
- Shot 04–07 environments, animation, audio alignment/sound design, complete draft review, and final 60 fps render remain outstanding.

## Animation upgrade render � 2026-12-18

- Added shot-specific character actions and routes in `projects/minecraft-secrets/anim/autokey.json`: hero movement and gestures, skeleton aim/fire, Creeper reactions, Enderman approach/head motion, Cat approach, honey fall/landing, and Nether bed/panic/explosion beats.
- Rendered the composition through Remotion's frame renderer to 3,242 JPEG frames, then encoded and muxed with standalone FFmpeg to avoid the bundled encoder crash. Existing voiceover, music, and SFX mix was retained.
- Replaced `out/minecraft-secrets/final/minecraft-secrets-final.mp4`; preserved the previous final as `minecraft-secrets-final-backup.mp4`.
- Verified the new MP4: H.264, 1080�1920, 60 fps, 3,242 video frames, 54.033 seconds, stereo AAC at 48 kHz. Full FFmpeg decode completed without errors.
- Reviewed a seven-shot contact sheet at representative times. Animated gestures and mob/action poses are visible, but this is not a full motion-by-motion or listening review. Remaining visual quality issues: Shot 05's fall/action is hard to read in the wide composition; Shot 06 is very dark; some shots still rely on simple staging and do not yet reach the requested reference-channel polish. These are not claimed as resolved.
- The provisional word alignment remains unverified. Framing/Safe Zone and missing backdrop warnings recorded above also remain.

## Cinematography and model polish pass - 2026-12-18

- Added authored camera cuts and perspective changes to Shot 06 for an establishing view, a closer bed interaction, and a wider explosion aftermath. The project framing gate reported 0 hard failures on the staged 7-shot pass; existing SAFE_ZONE warnings remain.
- Rebuilt the Nether bed staging as a low two-block white-pillow/red-mattress shape at floor level. Rendered frames show Steve leaning into the bed before the blast.
- Reduced the Nether blast lighting and fixed fractional explosion flash strength so the explosion remains visible without washing the entire picture white. The 2-frame blast moment was rendered again and visually inspected.
- Existing Dark Forest / Enderman work and staged camera choreography across Shots 01-07 were retained. Shot 01 and Shot 02 framing were not edited during this pass.
- Backdrop configuration files are now staged for the named environments, avoiding the prior missing-backdrop 404 requests. Renderer still emits a Three.js shader-gradient warning; it does not stop rendering.
- Rendered 3,242 1080x1920 frames at 60 fps through the Remotion frame renderer, then muxed the original audio mix with standalone FFmpeg. Narration, music, and SFX mix were retained without changes.
- New final: `out/minecraft-secrets/final/minecraft-secrets-final.mp4`. ffprobe reports H.264, 1080x1920, 60/1 fps, 3,242 frames, 54.033 seconds, stereo AAC at 48 kHz. Full FFmpeg decode completed without errors.
- Prior deliverable preserved at `out/minecraft-secrets/final/minecraft-secrets-final-backup.mp4`.
- Remaining quality notes: the Nether bed is represented with full voxel blocks and is still chunkier than the vanilla half-height bed model; Shot 06 remains a simplified set with a wide, sparse floor. SAFE_ZONE warnings and the shader-gradient warning remain. Word-level voice alignment is still provisional; the mixed audio was preserved.
