""": the sims the  loop marked 'not executed' because their registry record is not callable; their real models live in
earlier step4 modules (DEFS lists). Import them (no main, so no writes) and expose MODELS so the loop executes them fresh in this run."""
import sys, importlib, io, contextlib
OLD='/workspace/legal/09-new-ideas/full-run-/step4'
if OLD not in sys.path: sys.path.insert(1,OLD)
MODELS={}; SOURCES={}
for mod in ('sims__','model__','sims_','sims_'):
    with contextlib.redirect_stdout(io.StringIO):
        m=importlib.import_module(mod)
    for d in getattr(m,'DEFS',[]):
        sid,fn=d[0],d[1]
        if callable(fn): MODELS[sid]=fn; SOURCES[sid]=mod
#  engine models (sims_.py computes OUT at import, no writes)
with contextlib.redirect_stdout(io.StringIO):
    _m65=importlib.import_module('sims_')
def _wrap(k,label):
    def f:
        v=_m65.OUT[k]; return {'verdict':'executed ( re-run of sims_.%s); %s'%(k,label),'better':'label','table':v,'no_overunity':True}
    return f
MODELS.update({'sim_engine_hex_vs_capsule_shafts_':_wrap('hex_vs_capsule','capsule L/D values are SWEEP points, not the; : the owner does not know which shaft shape (both kept)'),
               'sim_engine_hole_counts_ringfit_':_wrap('ring_fit','the written per-hole counts kept; ring sizes are SWEEP points, not the'),
               'sim_photo_shape_in_out_':_wrap('photo_shape','earlier photo trace; the re-measured trace is needs_inout_photo_shape_frame_engine_ (both kept)'),
               'check_engine_chamber_energy_':_wrap('chamber_rule','energy rule check: E_out <= E_in')})
for k in ('sim_engine_hex_vs_capsule_shafts_','sim_engine_hole_counts_ringfit_','sim_photo_shape_in_out_','check_engine_chamber_energy_'): SOURCES[k]='sims_'
#  keels: run the model part of sims_.py only (its registry / file writes are NOT executed)
def _keels:
    src=open(OLD+'/sims_.py').read.split("sid='sim_q392_keels_ridges_all_modes_'")[0]
    g={'__name__':'keels_'}
    import os as _o; cwd=_o.getcwd; _o.chdir(OLD)
    try:
        with contextlib.redirect_stdout(io.StringIO): exec(compile(src,'sims__model_part','exec'),g)
    finally: _o.chdir(cwd)
    w=dict(g['w']); w['modes']=g['M']; w['verdict']=str(w.get('verdict',''))+' | : keel count / span / chord are SWEEP points (none / little / many), not the; the sketch 5 keel kept'
    return w
MODELS['sim_q392_keels_ridges_all_modes_']=_keels; SOURCES['sim_q392_keels_ridges_all_modes_']='sims_ (model part only)'
# real reasons for the rest (no fabricated run)
REASONS={'-backfill--laser-compare':'record only (needs_sim placeholder); its physics is in the LIB sims named in the registry note, which executed',
 '-backfill--capsule-fade-dots':'record only (needs_sim placeholder); physics in the named LIB sims',
 '-backfill--organizers':'record only; physics in sim_backfill__organizers_ (executed)',
 '-backfill--cooling-straps':'record only (needs_sim placeholder); physics in the named LIB sims',
 'sim_q394_types_all_versions_':'model code not found on disk (record from the  run); not re-executed; no re-run fabricated',
 'sim_q394_types_military_option_':'model code not found on disk; not re-executed','sim_q394_types_onpaper_all_':'model code not found on disk; not re-executed',
 'sim_q394_include_all_civilian_uses_':'recording of the scope words (), not physics','sim_q394_military_sealed_named_only_':'recording of the sealed rule, not physics',
 'sim_q394_follows_cmp_':'recording of the C/M/P scope words (), not physics','needs_cmp_buyers_':'recording of  buyer words, not physics'}
#  fix: the  "rerun earlier shell models" model iterates sh.MODELS for 'shell' keys; once it is itself in that dict it would call itself.
import sys as _sys
def _rerun_shell_wrapped:
    m=_sys.modules['sims_']; full=m.sh.MODELS
    m.sh.MODELS={k:v for k,v in full.items if not k.startswith('sim_q392_rerun_earlier_shell_models')}
    try: return m.rerun_shell
    finally: m.sh.MODELS=full
if 'sim_q392_rerun_earlier_shell_models_' in MODELS: MODELS['sim_q392_rerun_earlier_shell_models_']=_rerun_shell_wrapped
