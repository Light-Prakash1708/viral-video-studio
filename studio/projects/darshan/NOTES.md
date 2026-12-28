
## Voice change (user, 27 Dec 2026): "use eleven labs for indian philoshphy voice too make it indian sanskrit voice so that it is able to pronounce every word correctly"
The local VoxCPM2 narration (46 of 53 lines recorded) is replaced by an ElevenLabs Indian voice. Sanskrit and Hindi words go in as Devanagari; every line is checked before it is used. The local takes stay in vo_raw as a fallback only.

## Look change (user, 27 Dec 2026): "don't use painiting for the philosphy video make it fast like other videos but more cinematic"
No more image-model backgrounds. Every place is drawn in code in the flat animated style of the ghost film's living world (engine/khunia/sets.js is the pattern), with richer light, depth layers, mist and camera moves.

## The Short (user, 28 Dec 2026): "For the Indian philosophy video make a short also so that it attracts more viewer for the main video , make it more cinematic and interesting with better animation"
projects/pshort: 9:16, 51 s, "Where did she go?". Same narrator and child voices as the film. Ends on the cliffhanger (seventy years later a little girl asks him the same question; he opens his mouth; cut), end card points to the full film. make_vo.py builds the voice track and word times, mix.py the sound, scenes/shots/film.js the pictures (needs scenes/shots/close.js = darshan's opening.js).
