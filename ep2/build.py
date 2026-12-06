# packs web/ into dist/ (what gets published)
import os,json,base64,shutil,glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('dist/a',exist_ok=True)
files=['index.html','core.js','game.js','weather.js','lib.js','levels3.js','levels4.js','levels5.js','ui.js','data.json']
if os.path.exists('web/a/intro2.mp4'): files.append('a/intro2.mp4')
for f in files: shutil.copy('web/'+f,'dist/'+f)
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
for k,pat in (('img','web/a/*.png'),('snd','web/a/snd/*.mp3')):
    json.dump({os.path.splitext(os.path.basename(f))[0]:b(f) for f in sorted(glob.glob(pat))},open(f'dist/{k}.json','w'),separators=(',',':'))
for f in glob.glob('dist/**/*',recursive=True):
    if os.path.isfile(f): print(f,os.path.getsize(f)//1024,'KB')
