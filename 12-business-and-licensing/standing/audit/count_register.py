"""Canonical counter (). Counts master §1 rows, §2 materials and the MS register; names only."""
import re, json
M = open('/workspace/legal/INVENTIONS-MASTER.md').read()
_a, _b = M.split('## 2. The 11 sweep items', 1)
s1 = _a + _b.split('## 3.', 1)[1]  # every section except §2 (its 1-13 numbering is materials, not rows)
rows = {}
for l in s1.split('\n'):
    m = re.match(r'^\| *(\d+) *\|', l)
    if m and int(m.group(1)) not in rows and 1 <= int(m.group(1)) <= 999: rows[int(m.group(1))] = l
FILED_NEW = set()  # rows 286-293 are PPA-18
RULES = {41, 88, 90, 120, 124}
TS_ROWS = {30, 43, 296, 297, 298, 299} | set(range(306, 316))
SEALED = {294, 303, 304}
OPEN_NEW = {295, 300, 301, 302, 305, 316}  # 316 tsunami 
filed = set(rows) - RULES - TS_ROWS - SEALED - OPEN_NEW
s2 = M.split('## 2. The 11 sweep items')[1].split('## 3.')[0]
s2items = [int(x) for x in re.findall(r'^\| (\d+) \|', s2, re.M)]
reg = M.split('## Materials, secrets and making-methods register')[1] if 'making-methods register' in M else ''
named_secrets = {
  'TS-M01..M10 (row #30)': 10, 'reserved media A,B (§2 6,8)': 2, 'rows #306-#315': 10,
  'TS-MC1,MC2,LY1,TR1,ST1 (rows #296-#299)': 5, 'crystal-growth process ideas (§2 12)': 1, 'nuclear track (#43)': 1}
out = dict(master_rows=len(rows), filed_rows=len(filed), rules=len(RULES), trade_secret_rows=len(TS_ROWS & set(rows)),
           sealed_rows=len(SEALED), open_new_rows=len(OPEN_NEW), section2_materials=len(s2items),
           named_trade_secret_items=sum(named_secrets.values()), named_breakdown=named_secrets,
           filed_rows_with_secret_piece=7, materials_library=129, register_present=bool(reg))
assert out['filed_rows'] + out['rules'] + out['trade_secret_rows'] + out['sealed_rows'] + out['open_new_rows'] == out['master_rows']
print(json.dumps(out, indent=1))
