import json, csv
A=json.load(open('all.json'))
other={7,8,9,10,11,12,13,14,16,17,18,24,33,34,37,42,43,46,47,48,60}
done={60:'Spider factory',69:'Pykrete-X ice module',75:'Water-side building retrofits',76:'Dataplex',78:'Waste-to-energy hubs',90:'Inner-gyro ship and submarine-ship hybrid',92:'Inner-gyro ship and submarine-ship hybrid',93:'Underwater barge tunnel',94:'Cargo hull',100:'HelioMesh and HelioMesh Prime',114:'Steel furnace',116:'Super-battery',119:'Basalt rebar',121:'Oil refinery',122:'Ceramic panels',124:'Radiation shielding'}
out=[];mine=[]
for a in A:
    s=set(a['rows'])
    if a['status']!='Filed': own,why='other stream','unfiled or trade secret'
    elif s<=other: own,why='other stream','all filings in the other list'
    elif s&other:
        p=a['rows'][0]
        own='other stream' if p in other else 'this stream'
        why=f'spans both; primary filing is row {p} (first listed)'
    else: own,why='this stream','no filing in the other list'
    if a['id'] in done: own,why='already done','batch2-reviewed: '+done[a['id']]
    if own=='this stream': mine.append(a)
    out.append([a['id'],a['name'],a['status'],' '.join(map(str,a['rows'])),own,why])
with open('MAPPING.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['audit_id','name','status','filing_rows','owner','reason']); w.writerows(out)
json.dump(mine,open('mine.json','w'),indent=1)
print(len(mine))
for a in mine: print(a['id'],a['name'][:60],'||',a['claim'][:110],'||',a['base'][:70],'||',a['old'].replace('/workspace/legal/','')[:90])
