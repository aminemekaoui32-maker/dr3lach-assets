import json, os, sys, urllib.parse, urllib.request
KEY=os.environ["PIXABAY_API_KEY"]; OUT="/home/user/dr3lach-assets/assets/footage"
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"DrAlachVideo/1.0"}),timeout=60))
meta=json.load(open(OUT+"/pixabay.json")) if os.path.exists(OUT+"/pixabay.json") else {}
for spec in sys.argv[1:]:
    name,kind,q=spec.split("|")
    if kind=="v":
        d=get("https://pixabay.com/api/videos/?"+urllib.parse.urlencode({"key":KEY,"q":q,"per_page":20,"safesearch":"true"}))
        best=None
        for h in d["hits"]:
            for k in ("large","medium"):
                v=h["videos"][k]
                if v.get("url") and v["height"]>=1080 and (best is None or (v["height"]>=2160)>(best[1]["height"]>=2160)):
                    best=(h,v); break
            if best and best[1]["height"]>=2160: break
        h,v=best; url=v["url"]; ext="mp4"
    else:
        d=get("https://pixabay.com/api/?"+urllib.parse.urlencode({"key":KEY,"q":q,"per_page":20,"image_type":"photo","orientation":"vertical","safesearch":"true"}))
        if not d["hits"]: d=get("https://pixabay.com/api/?"+urllib.parse.urlencode({"key":KEY,"q":q,"per_page":20,"image_type":"photo","safesearch":"true"}))
        h=d["hits"][0]; url=h.get("largeImageURL"); ext="jpg"
    fn=f"{OUT}/{name}.{ext}"
    urllib.request.urlretrieve(url,fn) if False else open(fn,"wb").write(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"DrAlachVideo/1.0"}),timeout=300).read())
    meta[name]={"file":os.path.basename(fn),"source":"Pixabay","page":h["pageURL"],"author":h["user"],"license":"Pixabay Content License","tags":h["tags"],"query":q}
    print(name,h["id"],h["tags"][:80])
json.dump(meta,open(OUT+"/pixabay.json","w"),ensure_ascii=False,indent=1)
