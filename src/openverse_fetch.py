import json,time,urllib.parse,urllib.request,sys,os
UA={"User-Agent":"DrAlachVideoBot/1.0 (short educational video; contact via GitHub aminemekaoui32-maker)"}
OUT="/home/user/dr3lach-assets/assets/sfx"; os.makedirs(OUT,exist_ok=True)
meta={}
def get(u):
    for i in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(20*(i+1)); continue
            raise
    return None
for name,q in [("impact","impact soft"),("swoosh","swoosh"),("shutter","camera shutter"),("gavel","gavel"),("pop","pop"),("notification","notification")]:
    d=get("https://api.openverse.org/v1/audio/?"+urllib.parse.urlencode({"q":q,"license_type":"commercial","license":"cc0,by","page_size":10}))
    if not d: print(name,"rate-limited"); continue
    ok=False
    for r in d.get("results",[]):
        dur=(r.get("duration") or 99999)/1000
        if dur>6 or not r.get("url"): continue
        try:
            data=urllib.request.urlopen(urllib.request.Request(r["url"],headers=UA),timeout=60).read()
        except Exception as e: continue
        ext=(r.get("filetype") or r["url"].rsplit(".",1)[-1])[:4]
        fn=f"{OUT}/ov-{name}.{ext}"; open(fn,"wb").write(data)
        meta[name]={"file":os.path.basename(fn),"title":r.get("title"),"creator":r.get("creator"),"license":r.get("license"),"license_version":r.get("license_version"),"page":r.get("foreign_landing_url"),"source":r.get("source"),"duration":dur}
        print(name,"->",r.get("title"),r.get("license"),dur); ok=True; break
    if not ok: print(name,"none")
    time.sleep(4)
json.dump(meta,open(OUT+"/openverse.json","w"),ensure_ascii=False,indent=1)
