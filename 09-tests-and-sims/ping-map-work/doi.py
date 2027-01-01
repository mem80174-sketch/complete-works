import sys,json,urllib.request
for d in sys.argv[1:]:
    try:
        m=json.load(urllib.request.urlopen('https://api.crossref.org/works/'+d,timeout=20))['message']
        print(d,'|',m['title'][0][:110],'|',m.get('container-title',[''])[0],m.get('volume',''),m.get('page',''),m['issued']['date-parts'][0][0],'|',', '.join(a.get('family','') for a in m.get('author',[])[:4]))
    except Exception as e: print(d,'ERR',e)
