# sync.sh "message" : copy the working studio into the repository, commit and push
R=/home/user/viral-video-studio/studio; cd ~/growkaz-stickman-studio; mkdir -p $R/engine/khunia $R/engine/darshan $R/tools $R/ghostart
mkdir -p $R/engine/lens; cp engine/lens/*.js engine/lens/*.json $R/engine/lens/; cp render.mjs $R/ 2>/dev/null; cp tools/{tts_qwen,yt,fmix,lines3d,align3d,upload3d}.py $R/tools/; cp engine/khunia/*.js $R/engine/khunia/; cp engine/darshan/*.js $R/engine/darshan/; cp tools/{el_align,child_lines,vo_finish,vo_level,vo_even,split_dp,words,pack,art}.py $R/tools/ 2>/dev/null
for p in khunia darshan signal naav library pshort outrage outthumb intersex interthumb genz genzthumb toontest; do mkdir -p $R/projects/$p/scenes/shots; for f in make_vo.py mix.py open_mix.py script.txt music.py cues.py recue.py drama.py sounds.py build.py art.py lm.json upload.py pack.json config.json lines.py acting.json say.json NOTES.md index.html; do [ -f projects/$p/$f ] && cp projects/$p/$f $R/projects/$p/; done; cp projects/$p/scenes/shots/*.js $R/projects/$p/scenes/shots/ 2>/dev/null; done; cp ~/ghostart/*.py ~/ghostart/g*.json $R/ghostart/; cp ~/media/ch/{finx,check,gsheet,sync}.sh $R/tools/
cd /home/user/viral-video-studio; git add studio; git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HK66cA9VgQRE2JRyW2F3kh"; git push -q -u origin claude/keen-cray-3hel5f 2>&1 | tail -1; git log --oneline -1; git status --short | wc -l
