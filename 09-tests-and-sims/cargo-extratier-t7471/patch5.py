p='CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py'
s=open(p).read()
old='''            extra_teu = r["teu_added"]
'''
assert old in s
s=s.replace(old,'''            extra_teu = (r["teu_usable"] - rows[0]["teu"]) if r["teu_usable"] is not None else 0.0
            r["teu_gain_usable_vs_plus0"] = extra_teu
''',1)
open(p,'w').write(s)
print('ok')
