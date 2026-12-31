"""Take a finished recording (ElevenLabs, your own voice, any language) and write down when each word is said.

    python recording.py "<film folder>" take.mp3 [en|hi|...]

Runs outside Blender, with any Python that has faster-whisper and numpy, and needs ffmpeg. It writes voice/narration.wav and
voice/words.json, the same files the command `voice` makes, so `look`, `render` and `finish` work as usual. Use it on computers
without the free narrator, for ElevenLabs takes with acting in them, and for languages the narrator doesn't speak.
Added for the Viral Video Studio."""
import sys, os, json, re, math, wave, subprocess, difflib, unicodedata
import numpy as np
RATE = 48000
def norm(w): return ''.join(c for c in unicodedata.normalize('NFKC', w.lower()) if c.isalnum() or unicodedata.category(c).startswith('M'))
def main(root, rec, lang='en'):
    from faster_whisper import WhisperModel
    f = json.load(open(os.path.join(root, 'film.json'), encoding='utf-8')); rec = rec if os.path.isabs(rec) or os.path.isfile(rec) else os.path.join(root, rec); t = f['narration'] if isinstance(f['narration'], str) else ' '.join(f['narration']); show = [w for w in re.sub(r'\[\s*[\d.]+\s*\]', ' ', t).split() if norm(w)]; lead, tail = float(f.get('lead', .9)), float(f.get('tail', 2.4))
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', rec, '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); h = RATE // 100; e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)]); on = np.where(e > max(.012, e.max() * .03))[0]; a = max(0, on[0] * h - RATE // 20); x = x[a:min(len(x), (on[-1] + 12) * h)]
    tmp = os.path.join(root, 'voice'); os.makedirs(tmp, exist_ok=True); p = os.path.join(tmp, 'take.wav'); save(p, x)
    W = [(norm(q.word), q.start, q.end) for s in WhisperModel(os.environ.get('WH', 'small'), device='cpu', compute_type='int8', cpu_threads=3).transcribe(p, language=lang, beam_size=5, word_timestamps=True, condition_on_previous_text=False)[0] for q in s.words if norm(q.word)]; want = [norm(w) for w in show]; T = [None] * len(want); hit = 0
    for b in difflib.SequenceMatcher(None, [w for w, _, _ in W], want, autojunk=False).get_matching_blocks():
        for k in range(b.size): T[b.b + k] = W[b.a + k][1:]; hit += 1
    i = 0
    while i < len(T):      # a word it wrote another way (35,000 for thirty five thousand) shares the time between its neighbours
        if T[i] is not None: i += 1; continue
        j = i
        while j < len(T) and T[j] is None: j += 1
        lo = T[i - 1][1] if i else 0.; hi = T[j][0] if j < len(T) else len(x) / RATE; L = np.cumsum([0] + [len(want[k]) + 1.5 for k in range(i, j)]); L = lo + (hi - lo) * L / L[-1]
        for k in range(i, j): T[k] = (float(L[k - i]), float(L[k - i + 1]))
        i = j
    words = [dict(word=w, start=round(lead + a, 3), end=round(lead + max(b, a + .05), 3)) for w, (a, b) in zip(show, T)]
    for a, b in zip(words, words[1:]): a['end'] = min(a['end'], max(b['start'], a['start'] + .03))
    F = math.ceil((words[-1]['end'] + tail) * 24); y = np.zeros(F * RATE // 24); s = int(lead * RATE); n = min(len(x), len(y) - s); y[s:s + n] = x[:n]; r = np.sqrt((x[np.abs(x) > .01] ** 2).mean()); y *= .115 / r; y = np.tanh(y * 1.1) / 1.1; save(os.path.join(tmp, 'narration.wav'), y); json.dump(dict(voice='recording', frames=F, seconds=round(F / 24, 2), words=words), open(os.path.join(tmp, 'words.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); os.remove(p)
    print('NARRATION %.1f seconds of film, %d of %d words heard as written' % (F / 24, hit, len(want))); [print('  %-18s %.2f' % (w['word'], w['start'])) for w in words[:400]]
    if hit < .8 * len(want): print('LOOK  many words were heard differently. Is this the right recording for this narration?')
def save(p, x):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes((np.clip(x, -1, 1) * 32767).round().astype('<i2').tobytes())
if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    main(*sys.argv[1:4])
