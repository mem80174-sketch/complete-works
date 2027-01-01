
import csv, json
F=list(csv.DictReader(open('/workspace/legal/filings-rigor-review-2026-12-28/FILINGS.csv')))
for f in F:
    print(f['#'], f['Application'], f['Docket'], f['Filing date'], '|', f['Plain-English name'][:90], '|T:', f['Test rigor'], '|A:', f['Prior art risk'], '|S:', f['Sufficiency'], '|O:', f['Overall strength'])
