
import csv,collections
csv.field_size_limit(10**8)
R=list(csv.DictReader(open('/workspace/legal/step4-all-sunday-0928/private/INCLUSION-MATRIX-ALL-ITEMS-PRIVATE.csv',errors='replace')))
print(open('/workspace/legal/step4-all-sunday-0928/private/STEP4-ALL-REPORT-SUNDAY-PRIVATE.md').read())
for r in R:
    c=r['categories']; i=r['item_id']
    if 'Sunday' in c or 'unfiled' in c or i.startswith(('SOLVE','UNFILED')) or (i.startswith('INV-') ):
        print(i,'|',c[:40],'|',r['track'],'|',r['verbatim_or_description'][:130].replace('\n',' '))
