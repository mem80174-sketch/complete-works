import sys,urllib.request,re
for i in sys.argv[1:]:
    t=urllib.request.urlopen('http://export.arxiv.org/api/query?id_list='+i,timeout=30).read().decode()
    e=t.split('<entry>')[1]
    print('==',i,re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1)),'|',re.findall(r'<name>(.*?)</name>',e)[:3],re.search(r'<published>(.*?)</',e).group(1)[:4])
    print(re.sub(r'\s+',' ',re.search(r'<summary>(.*?)</summary>',e,re.S).group(1)))
