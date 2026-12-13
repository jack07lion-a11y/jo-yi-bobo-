# icon.py <dir> must have run: writes Android mipmaps + web icon from its layers
import os,sys
from PIL import Image,ImageDraw
S=sys.argv[1]+'/';ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
R=ROOT+'/android/res/'
bg=Image.open(S+'bg216.png');fg=Image.open(S+'fg216.png');flat=Image.open(S+'flat216.png')
rs=lambda im,n:im.resize((n,n),Image.NEAREST if n>=216 else Image.BOX)
for k,(l,a) in {'mdpi':(48,108),'hdpi':(72,162),'xhdpi':(96,216),'xxhdpi':(144,324),'xxxhdpi':(192,432)}.items():
    d=R+f'mipmap-{k}/';os.makedirs(d,exist_ok=True);ic=rs(flat,l)
    m=Image.new('L',(l*4,l*4),0);ImageDraw.Draw(m).rounded_rectangle([0,0,l*4-1,l*4-1],l*4//6,fill=255);m=m.resize((l,l),Image.LANCZOS)
    sq=Image.new('RGBA',(l,l),(0,0,0,0));sq.paste(ic,(0,0),m);sq.save(d+'ic_launcher.png')
    mr=Image.new('L',(l*4,l*4),0);ImageDraw.Draw(mr).ellipse([0,0,l*4-1,l*4-1],fill=255);mr=mr.resize((l,l),Image.LANCZOS)
    rd=Image.new('RGBA',(l,l),(0,0,0,0));rd.paste(ic,(0,0),mr);rd.save(d+'ic_launcher_round.png')
    rs(bg,a).save(d+'ic_launcher_background.png');rs(fg,a).save(d+'ic_launcher_foreground.png')
flat.resize((512,512),Image.NEAREST).save(ROOT+'/android/icon-512.png')
flat.resize((192,192),Image.NEAREST).save(ROOT+'/ep1/web/a/icon.png')
