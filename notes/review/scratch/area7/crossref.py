import json,urllib.request,sys
dois="""10.1119/1.2830526
10.1063/1.1705193
10.1086/151796
10.1103/PhysRevLett.13.789
10.1017/9781316338612
10.12942/lrr-2014-4
10.2307/1968714
10.12942/lrr-2014-2
10.1103/PhysRevLett.4.337
10.1038/nature01997
10.1093/mnras/77.2.155
10.1103/PhysRev.169.1017
10.1086/181708
10.1103/PhysRev.131.435
10.1103/PhysRev.136.B1224
10.1063/1.1665603
10.1007/BF02345020
10.1103/PhysRevD.14.870
10.1103/PhysRevLett.46.1351
10.1007/BF02198293
10.1103/PhysRevD.61.067503
10.1103/PhysRevLett.93.261101
10.1086/378785
10.3847/0004-637X/829/1/55
10.1103/PhysRevX.11.041050
10.1088/0264-9381/15/6/024
10.1119/1.1852541
10.1103/PhysRevLett.75.1260""".split()
for d in dois:
    try:
        r=urllib.request.Request("https://api.crossref.org/works/"+d,headers={"User-Agent":"refcheck/1.0"})
        m=json.load(urllib.request.urlopen(r,timeout=30))["message"]
        au="; ".join((a.get("given","")+" "+a.get("family","")).strip() for a in m.get("author",[])[:4])
        yr=(m.get("issued",{}).get("date-parts",[[None]])[0][0])
        print(d,"|",au,"|",(m.get("title") or [""])[0],"|",(m.get("container-title") or [""])[0],"|",m.get("volume"),"|",m.get("issue"),"|",m.get("page"),"|",m.get("article-number"),"|",yr,"|",m.get("publisher"))
    except Exception as e:
        print(d,"ERROR",e)
