import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=2.5,scale=36:64','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,64,36,3).astype(int)
    d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2,3))
    print(f.split('/')[-2],'sec',round(len(a)/2.5),'bigChanges',(d>30).sum(),'nearlyStill',(d<2).sum(),'of',len(d),'mean',round(d.mean(),1))
