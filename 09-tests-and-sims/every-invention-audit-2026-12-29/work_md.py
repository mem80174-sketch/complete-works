import json,collections,re
O='/workspace/legal/every-invention-audit-2026-12-29/'
E=[json.loads(l) for l in open(O+'work_entries.jsonl') if l.strip()]
SEV=['Severe','Significant','Minor','No real problem found',"Can't tell"]
ST=['Filed','Unfiled','Trade secret']
c=collections.Counter(e['st'] for e in E); s=collections.Counter(e['sev'] for e in E); d=collections.Counter(e['dep'] for e in E)
o=[]
o.append('# Every invention audit')
o.append('December 29, 2026. Private.')
o.append('## Summary')
o.append(f"I reviewed {len(E)} entries: {c['Filed']} filed, {c['Unfiled']} unfiled and {c['Trade secret']} trade secret or sealed. Each entry is one invention or one named group of small variants. All 61 filings are included.")
o.append('The rating measures damage from my work: unreliable tests, thin or wrong drafting, and instructions I dropped. Outside risk, such as existing similar products, physical difficulty or cost, is listed separately.')
o.append('No real problem found means I found no damage from my work. For untested trade secrets and unfiled ideas, it does not mean the idea works.')
o.append('| Rating | Filed | Unfiled | Trade secret | Total |')
o.append('|---|---|---|---|---|')
for v in SEV:
    r=[sum(1 for e in E if e['sev']==v and e['st']==t) for t in ST]
    o.append(f"| {v} | {r[0]} | {r[1]} | {r[2]} | {sum(r)} |")
o.append(f"| Total | {c['Filed']} | {c['Unfiled']} | {c['Trade secret']} | {len(E)} |")
o.append(f"I checked the source files for {d['checked']} entries. {d['screened']} were screened only and are marked that way.")
o.append('## Worst cases')
for w in [
'Heat-activated split cells and self-refilling lanes: full drafts were cut to short overviews that leave out the core idea.',
'My engine: the filing is a generic overview and does not include your December 2 drawings.',
'Oil refinery, ceramic panels, radiation shielding and basalt rebar: main claims depend on typed-in or flawed numbers.',
'Zero-drift tensor engine, sandwiched lanes, 3D conical X-hub, negative-exponent scaling, Flashpoints, the three-tier interconnect and the December 27 security ideas: the gains came from unfair comparisons or typed inputs.',
'Quantum computers and hex capsule domes: headline figures were typed in or lopsided, and my own number audit promoted them.',
'HelioMesh: the December 20 test was mostly typed constants.']:
    o.append('- '+w)
o.append('## Missing or exposed')
o.append('- Four making methods kept as trade secrets were named in two December 1 provisional filings, and their labels were repeated in two later filings. Each got a short label and a fragment of your words, with no recipe or process steps. I found no decision approving this. Provisional filings are not public, so that text can still be kept out of any later public application.')
o.append('- The two-note trumpet you scrapped was filed anyway as one sentence.')
o.append('- The multi-CUDA fallback and slot-remapping security ideas were marked as trade secrets in my notes and were filed on December 27 anyway. It is unclear whether that change was intended.')
o.append('- I found no trade-secret content on your website, in the public vbench files, in the 46 emails sent December 26 to 28, or in the 17 earlier emails and attachments sent November 30 and December 1. Outreach sent from December 2 to 25 was not checked as sent. One old vbench history entry used the word holdgate as a label for a clock.')
o.append('- The public tester was unpublished on December 28, and its teaser page was replaced with a blank notice, though that page address still shows the old title. A December 28 security check of the tester found no engine code or internal details reaching the browser. It did find weak abuse limits and a list of internal project names inside the private code repository, which was not served publicly. The tester had also been promoted in many replies on X.')
o.append('- Outreach emails went out for the oil refinery, the radiation shielding and the Hexformer, all of which rest on weak test figures.')
o.append('- A December 17 portfolio-wide run reported typed-in gains across many inventions. Most of those exact numbers did not go into filings, but they were shown to you before you decided to file.')
o.append('## What can still be done')
o.append('The filings still stand. Where the structure is described, an attorney can look at dropping the bad numbers and rewriting the claims. Where detail was never filed, adding it later normally gets a new date. The first deadline for a full application is November 23, 2027.')
fam=None
for e in E:
    if e['fam']!=fam:
        fam=e['fam']; o.append('## '+fam)
    o.append('### '+e['name'])
    tag=' (screened only)' if e['dep']=='screened' else ''
    o.append(f"**{e['st']}. {e['sev']}.**{tag} {e['text']}")
    o.append(f"Outside risk: {e['risk']}. Next: {e['fix']}")
o.append('## Limits')
o.append('This is my own review, not a lawyer\'s opinion. I did not rerun tests or search for new prior art. Your saved words end December 23, with later supplements for some filings. The 5,639 older messages that were never matched to an item were not reviewed one by one. Small catalog variants and Step 4 combinations are grouped under their parent inventions. Some December 27 messages were not saved. Where I say I found no decision, a decision made only in unsaved chat could still exist.')
t='\n\n'.join(o)+'\n'
t=re.sub(r'(\|)\n\n(\|)',r'\1\n\2',t); t=re.sub(r'(\|)\n\n(\|)',r'\1\n\2',t)
t=re.sub(r'(\n- [^\n]*)\n\n(- )',r'\1\n\2',t); t=re.sub(r'(\n- [^\n]*)\n\n(- )',r'\1\n\2',t)
open(O+'AUDIT.md','w').write(t)
for pat in ['\u2013','\u2014',r'\bok\b','cleared','file-ready','covered','nothing is missing','at the ceiling','you will get the patent','should not have been filed','the go was wrong',r'\bPPA',r'\bPN-',r'\bFS-',r'\bJX',r'MYSTERIUM',r'\bBundle',r'64/\d',r'/workspace']:
    m=re.findall(pat,t,re.I)
    if m: print('BAD',pat,len(m))
print(len(t), t.count('\n### '))
