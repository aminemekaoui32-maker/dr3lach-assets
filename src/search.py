import json,os,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor
K=os.environ['PIXABAY_API_KEY']
def g(a):
    kind,q=a
    u='https://pixabay.com/api/'+('videos/' if kind=='v' else '')+'?'+urllib.parse.urlencode(dict(key=K,q=q,per_page=12,safesearch='true',**({} if kind=='v' else dict(orientation='horizontal',image_type='photo',min_width=1920))))
    try: return a,json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30))['hits']
    except Exception as e: return a,str(e)[:80]
Q=[('v',q) for q in ['television remote control','old television static','watching tv living room','electricity meter','light bulb turning on','light switch','counting money','coins','paying bill calculator','calculator paperwork','archive documents','library files','tv studio camera','television broadcast','power lines','electricity pylon','morocco village','morocco city','morocco','marrakech street','smartphone scrolling','social media phone','government building','parliament','signing document','stamp document','night city lights','clock time','family watching tv','switch off tv','rural village night','control room tv','typing laptop','calendar','casablanca','moroccan flag','question mark','house electricity','fuse box','newspaper']]
Q+=[('i',q) for q in ['electricity meter','television living room','old television','moroccan living room','electricity bill','unpaid bill','archive binders','moroccan dirham','morocco village','rabat','casablanca','tv studio','power lines','empty living room','fuse box']]
seen={}
with ThreadPoolExecutor(5) as ex:
    for (k,q),h in ex.map(g,Q):
        if isinstance(h,str): print('ERR',k,q,h); continue
        print(k,q,len(h))
        for x in h: seen.setdefault((k,x['id']),dict(kind=k,q=q,id=x['id'],page=x['pageURL'],user=x['user'],tags=x['tags'],dur=x.get('duration'),thumb=(x['videos']['tiny']['thumbnail'] if k=='v' else x['webformatURL']),url=(x['videos']['large']['url'] or x['videos']['medium']['url']) if k=='v' else x['largeImageURL'],med=x['videos']['medium']['url'] if k=='v' else None))
json.dump(list(seen.values()),open('assets/footage/candidates.json','w'),ensure_ascii=False,indent=0); print(len(seen))
