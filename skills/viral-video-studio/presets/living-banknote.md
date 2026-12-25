# Preset: Living Banknote (book / money documentary)

First used on *The Psychology of Money, Part 1* (Dec 2026). GrowKaz engine, `style: "note"`, 16:9, 24 fps.

**Look** cream paper, engraved guilloche rosettes, sun rays; mid-century gouache toons cut out with a cream edge and
hatched shade; real photos and film printed in green-black ink, oval banknote portraits; chapter cards are banknotes
whose value is the lesson number; red/teal label strips; small source line bottom left on every real photo or number.

**Signature devices**
- `page()` a book page with the exact quote; marker swipe (`hl`), hand-drawn `circle`, `under`, each timed to the spoken word.
  Quote only short lines and name the chapter. One page per idea, highlight in 2 colours (contrast) + yellow (the point).
- `grid/axes/area/chart` graph paper with a drawn line, `write()` handwriting notes, `arrow()`; chalkboard maths.
- `pic/portrait/full/oldfilm` for archive media, `cite()` for the credit.

- Text energy: `strip()` slams in with impact lines, `slam()` is the giant extruded word for the loudest beats, `quake()` shakes the frame on its cue.
- `pop()` returns exactly 0 before its cue; test `k > 0` before drawing anything that is not scaled by it.

- Hooks use calm motion (user feedback: slamming text at the start felt forced). Set `softShots` in config.json to a regex of
  shot ids: text then fades and glides in over about a second, with no shake, overshoot or impact lines. Pair it with `in=fade`
  transitions and quiet paper / whoosh / shimmer cues instead of impacts.

**Sound rules (user feedback)** the marker is a soft felt swipe with nothing above ~2.6 kHz. Set `sfx.fitVoice: true`: every
effect gets a ceiling under the narrator and the speech band dips while they talk. Aim for voice 15+ dB above the bed.

**Files** `engine/note/{kit,toon,sets,all}.js`; stills in `engine/note/img`, 12 fps JPEG clips in `engine/note/clip/<name>/001.jpg`
(not in git), frame counts in `clips.js`.

**Pipeline**
1. `script.txt`: `id | gap | ex= voice= fx= || text with | picture cuts`
2. `tools/tts_lines.py projects/X --shard i/2` (free Chatterbox voice, each line checked by Whisper, resumable). Two workers use ~11 GB: do not render at the same time.
3. `tools/note_timeline.py projects/X --align` lines + gaps + word times + `story/cues.txt` -> shots.json, words.json, voiceover.wav
4. scenes in `scenes/shots/*.js` with `at(i, 'word', fallback)` for every beat
5. `tools/pen_sfx.py projects/X/sfx` marker, pencil, chalk, projector sounds
6. `tools/pom_music.py projects/X` orchestra + beats from `story/music.json` (moods per shot id, silence on the twist words)
7. low-res draft, approval, then 1080p.

**Check** what is in every archive clip before using it (contact sheet), never a title guess.
