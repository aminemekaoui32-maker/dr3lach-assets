"""crop the original footage to 1080x1920 around the subject: name -> (centre x 0..1, start s, length s)"""
import subprocess
from concurrent.futures import ThreadPoolExecutor
V={'tv-retro':(.51,2,5),'bulbs-on':(.55,2,5),'tv-static':(.5,0,5),'phone-touch':(.5,1,6),'calc-desk':(.2,0,6),'phone-yellow':(.68,0,6),'clock':(.5,0,6),'tv-man-night':(.5,0,4.9),'coins':(.5,3,6),'jemaa':(.3,0,5),'chefchaouen':(.65,0,6)}
I={'empty-room':.5,'folder-calc':.55,'archive-aisle':.5,'tv-room':.45,'remote':.5,'rabat':.17,'meters-wall':.3,'breaker':.4,'meter-dark':.75}
R='assets/footage/raw/'
def cv(n):
    x,s,d=V[n]; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-i',R+n+'.mp4','-t',str(d),'-an','-vf',f"crop='min(iw,ih*9/16)':ih:'max(0,min(iw-ow,iw*{x}-ow/2))':0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,fps=30,format=yuv420p",'-c:v','libx264','-crf','18','-preset','veryfast','-g','15','-movflags','+faststart',f'assets/reel/{n}.mp4'],check=True)
def ci(n): subprocess.run(['ffmpeg','-v','error','-y','-i',R+n+'.jpg','-vf',f"crop=ih*9/16:ih:'max(0,min(iw-ow,iw*{I[n]}-ow/2))':0,scale=1188:2112:flags=lanczos,unsharp=7:7:0.8",'-q:v','3',f'assets/reel/{n}.jpg'],check=True)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as e: list(e.map(cv,V)); list(e.map(ci,I))
    # clean close-up of the bill line (service name only)
    subprocess.run(['ffmpeg','-v','error','-y','-i','assets/prep/bill-enhanced.png','-vf','crop=1200:1080:1962:1290,scale=1400:-2:flags=lanczos','-q:v','2','assets/reel/bill-name.jpg'],check=True)
