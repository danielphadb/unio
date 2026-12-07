import json,sys,urllib.request,urllib.parse
q=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 12
u="https://www.blenderkit.com/api/v1/search/?"+urllib.parse.urlencode({"query":f"{q} is_free:true asset_type:model","page_size":60})
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"immoviz"}),timeout=60))
k=0
for r in d["results"]:
    p=r.get("dictParameters") or {}
    fc=p.get("faceCount") or 0
    if fc>600000: continue
    print(r["assetBaseId"],"|",r["name"],"|",r.get("license"),"|",fc,"|",p.get("dimensionX"),p.get("dimensionY"),p.get("dimensionZ"),"|",(r.get("author") or {}).get("fullName"))
    k+=1
    if k>=n: break
