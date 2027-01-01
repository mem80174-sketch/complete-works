import sys,re,html
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8',errors='ignore').read()
    def m(p):
        x=re.search(p,t,re.S); return html.unescape(re.sub('<[^>]+>','',x.group(1))).strip() if x else ''
    title=m(r'<meta name="DC.title" content="([^"]*)"')
    ab=m(r'<section itemprop="abstract".*?</h2>(.*?)</section>') or m(r'<div class="abstract"[^>]*>(.*?)</div>')
    dates=[d for k,d in re.findall(r'<time itemprop="(priorityDate|publicationDate)" datetime="([^"]+)"',t)][:2]
    assignee=m(r'<dd itemprop="assigneeOriginal">(.*?)</dd>')
    print('##',f,'|',title,'|',assignee,'|',dates)
    print('  AB:',re.sub(r'\s+',' ',ab)[:600])
