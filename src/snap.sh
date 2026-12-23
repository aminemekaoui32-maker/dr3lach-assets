#!/bin/bash
# snapshot the end-ish moment of every shot, in 3 parallel workers, and tile contact sheets
O=$1; rm -rf $O; mkdir -p $O
python3 -c "
import json;s=json.load(open('output/shots.json'));t=[round(x['t']+(x['end']-x['t'])*.72,2) for x in s]
for k in range(3): open('$O/'+str(k)+'.txt','w').write(','.join(map(str,t[k::3])))"
for k in 0 1 2; do timeout 110 npx hyperframes snapshot --at $(cat $O/$k.txt) --no-end --keep -o $O/w$k > $O/$k.log 2>&1 & done; wait
python3 - $O <<'P'
import glob,re,sys
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/w*/at-*.png'),key=lambda p:float(re.findall(r'at-([\d.]+)s',p)[0])); print(len(f))
for p in range(0,len(f),20):
    im=Image.new('RGB',(4*480,5*270))
    for i,q in enumerate(f[p:p+20]): im.paste(Image.open(q).convert('RGB').resize((478,268)),(i%4*480,i//4*270))
    im.save(f'{sys.argv[1]}/sheet{p//20}.jpg',quality=85)
P
