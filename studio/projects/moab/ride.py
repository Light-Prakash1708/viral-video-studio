# ride.py : a hand on the fader. Every word of a line comes up to the line's own level, breaths and room stay down
import glob,wave,numpy as np
P='/root/growkaz-stickman-studio/projects/moab/vo/'
for f in sorted(glob.glob(P+'*.wav')):
    w=wave.open(f); s=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float64)/32768; h=int(.01*s); n=len(x)//h+1; y=np.pad(x,(0,n*h-len(x)))
    e=np.sqrt(np.convolve((y.reshape(n,h)**2).mean(1),np.hanning(23)/np.hanning(23).sum(),'same'))+1e-7; d=20*np.log10(e); T=np.percentile(d[d>-45],80)
    g=np.clip((T-2.5-d)*.72,-2,9); g*=np.clip((d-(T-27))/8,0,1)             # quiet speech is lifted, silence and breath are not
    k=np.hanning(19); g=np.convolve(np.pad(g,9,'edge'),k/k.sum(),'valid'); G=np.interp(np.arange(len(x)),(np.arange(n)+.5)*h,g); z=x*10**(G/20); m=np.abs(z).max(); z=z*min(1,.86/m)
    o=wave.open(f,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(s); o.writeframes((z*32767).astype('<i2').tobytes()); o.close()
