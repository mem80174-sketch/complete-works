import csv
for r in csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/REGISTER.csv')):
    print(r['n'], '|', r['name'], '|', r['family'], '|', r['status'], '|', r['stage1'], '|', r['dossier'], '|', r['messages_quoted'])
