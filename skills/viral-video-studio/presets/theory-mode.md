# Theory Mode (2D + 3D toy-world Shorts)

Vertical 9:16, 60 to 70 s, 30 fps. One true, odd story told in ONE continuous toy city on a desk.

**Look**
- Real 3D toon models with ink outlines (`engine/theory/kit.js`), painted sky card, miniature tilt blur.
- Characters are hand-inked 2D stickers standing in the 3D set (`engine/theory/toons.js`): `person`, `driver`, and the channel mascot `hero`.
- One object is a character. In the example the speed camera has a bendy neck and an eye that changes with its mood.
- "Theory Mode": when the script explains HOW something works, a circle wipe turns the same set into a glowing blueprint with moving parts. Bring the blueprint back once for the twist.

**Structure**
1. First frame already shows the odd object doing the odd thing.
2. Problem, the usual answer, one person with a different idea.
3. How it works (Theory Mode), then the real result with one big number.
4. "So why isn't this everywhere?": music drops out, honest twist in the blueprint.
5. One-line reframing, then a question to the viewer. The last frame flashes back into the first.

**Rules**
- Captions two or three words at a time around y 1480, never on a face. Text glides in, no slams.
- Voice first. Sound effects sit under the voice (`audio/mix.py`), music about 15 dB under with a drop at the twist.
- Every number on screen needs a source. Say what the trial did NOT prove.

**Files**: example project `studio/projects/speedcam` (`build.py` syncs beats to the voice, `cues.py` sound, `music.py` score, `sounds.py` custom effects). Quick stills: `studio/tools/film_sheet.sh "beat:0.5" out.jpg 0.36 6`.
