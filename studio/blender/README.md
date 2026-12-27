# Blender world for vertical Shorts (Cycles, headless)

Used by `studio/projects/speedcam2`: Blender renders the world, three.js draws the blueprint "Theory Mode", labels and captions.

1. `uv venv v --python 3.13 && uv pip install --python v/bin/python bpy numpy fonttools pillow`
2. Download the car models below into `/root/obj/glb/<first 8 characters of id>.glb`, then run `prep_cars.py <name>` for each.
3. `st.py out 28 8 "s1_1:.6" ...` renders quick stills (beat:position). `run.py out 34 6 shard shards [from-to]` renders frames and resumes where it stopped.
4. `export.py` writes light models for the blueprint, then render `projects/speedcam2` with `render.mjs`.

Files: `lib.py` shapes and materials, `town.py` street, school, traffic light and speed camera, `cast.py` eleven characters with expressions and poses, `realcar.py` cars and drivers, `film.py` every scene timed to the voice.

## Mumbai yellow-paint Short and the promise reel
- `mtown.py` (tracks, talking train, chawls, platform), `cast_m.py` (Raj and friends), `film_m.py` (every beat timed to the voice), `runm.py OUT PCT SPP SHARD SHARDS STEP THREADS` renders and resumes. Then `render.mjs --project projects/mumbai` adds Theory Mode, labels and captions.
- `party.py` renders the foil-balloon opening of `projects/promise`; the rest of that reel is kinetic type in `scenes/shots/film.js`.
- Narration: `tools/tts_qwen.py PROJECT SPEAKER` (Qwen3-TTS, Apache-2.0, runs locally) with per-line acting notes in `acting.json`; `tools/tempo.py` adjusts pace.

## Car model credits (CC BY 4.0, credit required in the video description)
- "Dodge Challenger 1970" by temp0.crazy: https://sketchfab.com/3d-models/915d29c2e6af4ef8a48a93337835f3c8
- "Beetle/Fusca (Version 1)" by soujagah: https://sketchfab.com/3d-models/cb6e82e73386448fb3b4e2dd25255a5e
- "Old Taxicab - Low poly model" by DanielZhabotinsky: https://sketchfab.com/3d-models/9e8f92a215784f3d8aaaaeab1bef54c4
- "'80s Generic USA Station wagon - Low poly model" by DanielZhabotinsky: https://sketchfab.com/3d-models/aa0becb6e854422596cac6b21bf79787
- "Oldsmobile Cutlass Supreme Sedan '71" by barbo-autos: https://sketchfab.com/3d-models/78f76d386a4341b0b71745bdc50fd5ab

The models themselves are not stored in this repository.
