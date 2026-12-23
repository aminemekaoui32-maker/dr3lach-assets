"""Download chosen Pixabay footage (API), conform to 1920x1080/30fps full-frame."""
import json,os,subprocess,sys,time,urllib.request,urllib.error
c={(x['kind'],x['id']):x for x in json.load(open('assets/footage/candidates.json'))}
V={ # id:(name,start,dur)
29483:('tv-retro',2,9),88738:('tv-static',0,8),217248:('tv-man-night',0,5),188871:('bulbs-on',2,8),113:('bulbs',0,8),91679:('coins',3,8),
5438:('calculator',0,9),3928:('calc-desk',0,9),272629:('bills-stress',0,8),349087:('files-fingers',2,9),164603:('archive-shelf',0,9),
164381:('camera',2,9),32071:('control-room',1,9),205625:('pylon-low',0,8),85824:('pylon-red',0,9),159678:('engineers',3,9),
149735:('chefchaouen',0,8),137321:('jemaa',0,8),133264:('flag-ma',4,9),103:('phone-touch',1,9),3180:('phone-street',1,9),735:('phone-hand',1,9),
7549:('clock',0,9),309083:('village-ma',0,9),49996:('pylons-sunset',2,9),24527:('typing',3,9),137535:('medina',1,9),
31851:('test-pattern',0,8),10749:('pylon-storm',0,5),173133:('pylon-inside',0,9),174003:('phone-yellow',0,9),35184:('casa-skyline',0,9)}
I={998265:'tv-room',5339245:'empty-room',954558:'moroccan-salon',2559790:'remote',96863:'meter-dark',5229750:'meters-wall',7776176:'meters-white',
1633406:'archive-paper',1850170:'archive-aisle',4922434:'studio-cam',899477:'press-cams',2349647:'kasbah-night',170128:'rabat',1080584:'breaker',1844964:'tv-legs',1205044:'folder-calc',923523:'folders-red',1627001:'salon-dark',3293203:'binders',1116587:'tv-red'}
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>10000: return
    for a in range(6):
        try:
            open(o,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()); return
        except Exception as e: time.sleep(4+4*a); err=e
    print('FAIL',o,err)
cred=[]
os.makedirs('assets/footage/raw',exist_ok=True)
for (k,D) in (('i',I),('v',V)):
    for id,v in D.items():
        done='assets/footage/'+(v+'.jpg' if k=='i' else v[0]+'.mp4')
        if os.path.exists(done): cred.append(dict(file=done,page=c[(k,id)]['page'],user=c[(k,id)]['user'])); continue
        x=c[(k,id)]; n=v if k=='i' else v[0]; raw=f'assets/footage/raw/{n}.'+('jpg' if k=='i' else 'mp4'); get(x['url'],raw)
        out=f'assets/footage/{n}.'+('jpg' if k=='i' else 'mp4')
        if k=='i': subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-vf','scale=2304:1296:force_original_aspect_ratio=increase:flags=lanczos,crop=2304:1296','-q:v','3',out])
        else: subprocess.run(['ffmpeg','-v','error','-y','-ss',str(v[1]),'-i',raw,'-t',str(v[2]),'-an','-vf','scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-g','15','-movflags','+faststart',out])
        cred.append(dict(file=out,page=x['page'],user=x['user'])); print(n,os.path.getsize(out)//1024 if os.path.exists(out) else 'MISSING',flush=True)
json.dump(cred,open('assets/footage/credits.json','w'),ensure_ascii=False,indent=1)
