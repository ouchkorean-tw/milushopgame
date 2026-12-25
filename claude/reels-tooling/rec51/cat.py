import sys,os,subprocess,tempfile
# usage: cat.py out.mp4 dir:start:end [dir:start:end ...]  (end exclusive; hold:N repeats last frame)
out=sys.argv[1];fr=[]
for seg in sys.argv[2:]:
    if seg.startswith('hold:'):
        fr+= [fr[-1]]*int(seg[5:]); continue
    p=seg.split(':');d,a,b=p[:3];fs=sorted(os.listdir(d));fs=[os.path.join(d,f) for f in fs if f.endswith('.png')]
    sub=fs[int(a):(int(b) if b else None)]
    if len(p)>3:
        n,m=map(int,p[3].split('/'));sub=[f for k,f in enumerate(sub) if k%m<n]
    fr+=sub
td=tempfile.mkdtemp()
for k,f in enumerate(fr): os.symlink(os.path.abspath(f),f'{td}/{k:05d}.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{td}/%05d.png','-vf','scale=1080:1920','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-preset','slow','-r','30','-an','-movflags','+faststart',out],check=True)
print(out,len(fr),'frames',len(fr)/30,'s')
