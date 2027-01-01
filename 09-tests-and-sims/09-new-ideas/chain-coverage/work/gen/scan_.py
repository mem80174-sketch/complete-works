# Hand classification () of the 125 unplaced version gaps and the 234 adopted picks.
PLACE125={'ACC6':'B','EN-CA':'A','EN-MAT11':'B','HADAPT1':'A','HB1EGAS1':'B',
 'HCHAINORB1':'C','HGPUCUDA1':'A','HGPUOWN1':'A','HLATCORE1':'A','HLATSUPCH1':'A',
 'HLAYMAK1':'B','HPICKSC1':'B','HSENSREDUN1':'C','HSTRBND1':'B','HTRAILSPLIT1':'C','HVACCOOL':'A','HVACCTRL':'A','HWTSECOND1':'C'}
DUP={'HC4B':'#67 (filed)','HD1H':'#57 (filed)','HD1G':'#56 (filed)','HD1E':'#54 (filed)','HD1C':'#52 (filed)','HD1B':'#51 (filed)','HD1A':'#50 (filed)','HC2D':'#64 (filed)','HC2C':'#63 (filed)','HC2B':'#62 (filed)','HC2A':'#61 (filed)','HC4A':'#66','HC4C':'#68','HC4D':'#69','HC4E':'#70','HC4F':'#71 (PN-8D)','HD1D':'#53','HD1I':'#58','HD1J':'#59 (PN-8D)','HD1K':'#60',
 'HSYLINH1':'#339','PEARTH1':'#145','PFREQNR1':'#156','PSPECTAN1':'#198','S2-01':'EN-MAT01','S2-02':'EN-MAT02','S2-04':'EN-MAT04','S2-06':'EN-MAT06','S2-11':'EN-MAT11',
 'EXP-7':'the self-heal loops + observer brain (EXP note: "not new")','EXP-12':'#266/#267 chip choices ("not new")','EXP-13':'Syldrun control + #266 densify ("not new")',
 'EXP-14':'#104/#171/#264 ("not new")','EXP-15':'#7 Prism HBM + #268 ("not new")'}
SEALED={'EN-NUCLEAR':'nuclear pointer','EN-SECRETS':'trade-secret pointer','EN-MAT06':'redacted medium','HBAITEXP':'security/kill-switch stamp','HREVTM1':'linked to sealed row #141',
 'HSWOFFPHYS1':'personal kill-switch; noted not new ()','PICK-SC7':'security / kill response','PICK236':'security bait','PICK237':'security bait','PICK238':'security bait',
 'PICK239':'security bait','PICK240':'security bait','PICK241':'security bait trace','PICK242':'security bait','PICK244':'security false door','PICK245':'owner-kill control plane'}
HOLD={'PICK85':'#320 storm family','PICK88':'#320 storm family','PICK89':'#320 storm family','PICK90':'#320 storm family','PICK91':'#320 storm family','PICK92':'#320 storm family',
 'PICK94':'#320 storm family','PICK105':'#320 storm family'}
NOTPRODUCT={'PICK211':'third-party review notes, not an invention','PICK212':'third-party business breakdown','PICK213':'third-party pricing breakdown','PICK155':'business sizing / pricing',
 'PICK246':'wording rule for filings','PICK177':'filing instruction','PICK--5':'filing checklist','PICK--2':'filing template fix','PICK--4':'intake cheat sheet',
 'PICK--2':'claim map','PICK--1':'upload set','PICK--3':'filing plan','PICK--2':'claim-scope list','PICK--3':'filing split',
 'STAND-ALL-MINE-ON-CARDS':'standing rule','STAND-NOSE-EYE':'standing rule (sensors #277/#285 already logged)','STAND-SPACE-BUILD':'standing rule','H2PUBLIC1':'disclosure record (kept for the ⚠ flag)',
 'HADAPT1x':''}
PUBLICPART_PREFIX=('P','EN-MAT0','EN-R','EN-APP')
PROCESS_DEFAULT='process / filing note, not a product'
EXPORT_RX=r'helio|space|orbit|satell|station|lunar|moon|sun ring|spin ring|launch|qubit|ion trap|trapped'
PUBLIC_FLAG={'HTRAILSPLIT1':'SPLITBAY trailer page public by Nov 7, 2026 — US bar date Nov 7, 2027 for what that page showed','HWTSECOND1':'part of water plan v1 (public Sep 29, 2026) — US bar date Sep 29, 2027'}
def classify(eid,name,in_picks):
    if eid in PLACE125: return 'PLACE',PLACE125[eid]
    for d,r in (('DUP',DUP),('SEALED',SEALED),('HOLD',HOLD),('NOT-A-PRODUCT',NOTPRODUCT)):
        if eid in r: return d,r[eid]
    if in_picks: return 'PLACE',None
    if eid.startswith(PUBLICPART_PREFIX) and not eid.startswith('PICK'): return 'PUBLIC-PART','public part / filed-app pointer, used in the combos but not the standing alone'
    if eid.startswith('MAT'): return 'NOT-A-PRODUCT','tid pointer only, no content'
    return 'PROCESS',PROCESS_DEFAULT
