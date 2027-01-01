import re,sys,html,subprocess,time
for id in sys.argv[1:]:
  for attempt in range(4):
    code=subprocess.run(['curl','-s','-L','-A','Mozilla/5.0','-o',id+'.html','-w','%{http_code}','https://patents.google.com/patent/%s/en'%id],capture_output=True,text=True).stdout
    if code=='200': break
    time.sleep(6)
  b=open(id+'.html',errors='ignore').read()
  t=re.search(r'<title>([^<]*)</title>',b)
  ab=re.search(r'<meta name="description" content="([^"]*)"',b)
  asg=re.findall(r'itemprop="assigneeOriginal"[^>]*>([^<]*)<',b)[:2]
  st=re.search(r'itemprop="legalStatusIfi"[^>]*>\s*(?:<[^>]+>\s*)*([^<]*)<',b)
  pd=re.search(r'itemprop="publicationDate"[^>]*>([^<]*)<',b)
  pr=re.search(r'itemprop="priorityDate"[^>]*>([^<]*)<',b)
  print(id, code, '|', t and ' '.join(html.unescape(t.group(1)).split()), '|', asg, '|', st and st.group(1).strip(), '| pub', pd and pd.group(1), '| prio', pr and pr.group(1), '|', ab and ' '.join(html.unescape(ab.group(1)).split())[:600])
