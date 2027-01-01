import json,sys,requests,time,os
D=os.path.dirname(os.path.abspath(__file__))+'/../raw'
S=requests.Session()
S.headers.update({'User-Agent':'Mozilla/5.0','Origin':'https://ppubs.uspto.gov','Referer':'https://ppubs.uspto.gov/pubwebapp/','Content-Type':'application/json'})
CASE=None
def login():
    global CASE
    r=S.post('https://ppubs.uspto.gov/api/users/me/session',data='-1',timeout=60)
    S.headers['X-Access-Token']=r.headers['X-Access-Token']
    CASE=r.json()['userCase']['caseId']
def search(q,n=500,start=0):
    if CASE is None: login()
    body={"start":start,"pageCount":n,"sort":"date_publ desc","docFamilyFiltering":"noFiltering","searchType":1,"familyIdEnglishOnly":True,"familyIdFirstPreferred":"US-PGPUB","familyIdSecondPreferred":"USPAT","familyIdThirdPreferred":"FPRS","showDocPerFamilyPref":"showEnglish","queryId":0,"tagDocSearch":False,
     "query":{"caseId":CASE,"hl_snippets":"2","op":"OR","q":q,"queryName":q,"highlights":"0","qt":"brs","spellCheck":False,"viewName":"tile","plurals":True,"britishEquivalents":True,
     "databaseFilters":[{"databaseName":"US-PGPUB","countryCodes":[]},{"databaseName":"USPAT","countryCodes":[]}],"searchType":1,"ignorePersist":True,"userEnteredQuery":q}}
    for i in range(3):
        r=S.post('https://ppubs.uspto.gov/api/searches/searchWithBeFamily',data=json.dumps(body),timeout=120)
        if r.status_code==200: return r.json()
        time.sleep(3)
    raise Exception(f'{r.status_code} {r.text[:300]}')
if __name__=='__main__':
    d=search(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 50)
    print('numFound',d.get('numFound'))
    for p in d.get('patents',[]):
        print(p.get('guid'),p.get('datePublished','')[:10],p.get('applicationFilingDate',[''])[0][:10] if isinstance(p.get('applicationFilingDate'),list) else p.get('applicationFilingDate'),(p.get('title') or '')[:90],'|',(p.get('assigneeName') or [''])[:1])

def doc(guid, source=None):
    if CASE is None: login()
    source = source or ('US-PGPUB' if guid.endswith(('A1','A2','A9')) else 'USPAT')
    r=S.get(f'https://ppubs.uspto.gov/api/patents/highlight/{guid}?queryId=1&source={source}&includeSections=true&uniqueId=',timeout=120)
    r.raise_for_status(); return r.json()
