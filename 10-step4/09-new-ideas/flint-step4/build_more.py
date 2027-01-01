import sys,runpy
sys.argv=['x']
src=open('repo-path/legal/11-go-to-market/ranking-/phone_pdfs.py').read().split("G='repo-path")[0]
exec(src)
G='repo-path/legal/11-go-to-market/'; F='repo-path/legal/09-new-ideas/flint-step4-/'
for md,pdf,mob in [(G+'CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md',G+'CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.pdf',G+'catalog-per-item-mobile'),
 (F+'RESULTS-.md',F+'RESULTS-.pdf',F+'results-mobile'),(F+'SIM-COVERAGE-.md',F+'SIM-COVERAGE-.pdf',F+'coverage-mobile'),('repo-path/legal/09-new-ideas/bait-step4-/RESULTS-.md','repo-path/legal/09-new-ideas/bait-step4-/RESULTS-.pdf','repo-path/legal/09-new-ideas/bait-step4-/results-mobile'),('repo-path/legal/09-new-ideas/materials-accel-step4-/RESULTS-.md','repo-path/legal/09-new-ideas/materials-accel-step4-/RESULTS-.pdf','repo-path/legal/09-new-ideas/materials-accel-step4-/results-mobile'),('repo-path/legal/09-new-ideas/vortex-step4-/RESULTS-.md','repo-path/legal/09-new-ideas/vortex-step4-/RESULTS-.pdf','repo-path/legal/09-new-ideas/vortex-step4-/results-mobile'),('repo-path/legal/09-new-ideas/vacuum-step4-/RESULTS-.md','repo-path/legal/09-new-ideas/vacuum-step4-/RESULTS-.pdf','repo-path/legal/09-new-ideas/vacuum-step4-/results-mobile'),('repo-path/legal/09-new-ideas/latch-step4-/RESULTS-.md','repo-path/legal/09-new-ideas/latch-step4-/RESULTS-.pdf','repo-path/legal/09-new-ideas/latch-step4-/results-mobile')]:
    build(md,pdf,mob)
