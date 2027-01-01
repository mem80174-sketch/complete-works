import re
p='/workspace/cargo-extratier-/partx.md'
s=open(p).read()
m={'1000':'1000','1002':'1001','1004':'1002','1006':'1003','1008':'1004','1010':'1005','1014':'1006','1016':'1007','1018':'1008','1020':'1009','1022':'1010','1012':'1011','1024':'1012','1026':'1013','1028':'1014'}
s=re.sub(r'\b10\d\d\b', lambda x: 'N'+m[x.group(0)] if x.group(0) in m else x.group(0), s)
s=re.sub(r'\bN(10\d\d)\b', r'\1', s)
s=s.replace('(1011-1014)','(1007-1014)')
open(p,'w').write(s)
print(sorted(set(re.findall(r'\b10\d\d\b', s))))
print([l for l in s.splitlines() if '1011-1014' in l or '1007-1014' in l])
