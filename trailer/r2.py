import os,sys
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import sys,subprocess
from multiprocessing import Pool
import tj
tj.say=lambda *a,**k:None
_say_orig=None
if __name__=='__main__':
    a,b=int(round(27.6*60)),int(round(54.8*60))
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 960x540 -r 60 -i - -c:v libx264 -preset veryfast -crf 8 -pix_fmt yuv444p tail960.mp4'.split(),stdin=subprocess.PIPE)
    with Pool(2) as pool:
        for x in pool.imap(tj.raw,range(a,b),chunksize=4): p.stdin.write(x)
    p.stdin.close(); assert p.wait()==0
