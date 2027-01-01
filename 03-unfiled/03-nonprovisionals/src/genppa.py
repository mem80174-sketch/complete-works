import glob, re, os, shutil
from build import *
L='/workspace/legal'
names={1:"PPA-1-starhitch-lifehaven.md",2:"PPA-2-px2-cold-core-module.md",3:"PPA-3-pxl-pxs-lightweight-hull.md",4:"PPA-4-wellspring-power-compute-campus.md",5:"PPA-5-sunreach-orbital-compute-and-return-packs.md",6:"PPA-6-swiftforge-fab-park.md"}
os.makedirs('/tmp/ppa',exist_ok=True)
for i in range(1,7):
    D=load(i)
    hdr=("**Status: draft, not filed.** Rewritten 12 November 2026 (Pacific Time) so that this provisional contains the full description, every figure and every claim of the matching nonprovisional draft NP-%d; that way every claim of the later nonprovisional is supported by the provisional and gets its filing date. Earlier version kept in `earlier-drafts-kept/`. **Not legal advice;** attorney review recommended. Upload `pdf/PPA-%d-specification.pdf` as Specification and `pdf/PPA-%d-drawings.pdf` as Drawings.\n\n" % (i,i,i))
    if i==3: hdr+="> **Export control and secrecy (read before filing).** Public, structural level only. USPTO may impose a secrecy order (35 U.S.C. 181). Do not file abroad or send the text abroad without the foreign filing licence (35 U.S.C. 184). Warship technical data falls under ITAR (USML Category VI). See `../07-export-control/itar-ear-note.md`.\n\n"
    if i==5: hdr+="> Space hardware can be export-controlled (ITAR USML Cat. XV / EAR 9x515); see `../07-export-control/itar-ear-note.md`.\n\n"
    md=hdr+build_md(D,provisional=True)
    open(f"{L}/02-patents/{names[i]}","w").write(md)
    dx=f"/tmp/ppa/PPA-{i}-specification.docx"; build_docx(D,dx,provisional=True); soffice_pdf(dx,f"{L}/02-patents/pdf")
    svgs=sorted(glob.glob(f"{L}/03-nonprovisionals/NP-{i}/drawings/*.svg"), key=lambda s:int(re.search(r'fig(\d+)',s).group(1)))
    drawings_pdf(D,svgs,f"{L}/02-patents/pdf/PPA-{i}-drawings.pdf",f"PPA-{i} drawings")
    for s in svgs: shutil.copy(s, f"{L}/02-patents/drawings/"+os.path.basename(s).replace('NP-','PPA-'))
    for k in ("specification","drawings"): shutil.copy(f"{L}/02-patents/pdf/PPA-{i}-{k}.pdf", f"{L}/patents-only/pdf/PPA-{i}-{k}.pdf")
    print(i,len(D['figs']))
