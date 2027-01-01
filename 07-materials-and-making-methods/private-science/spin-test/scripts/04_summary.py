import json, os
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results.json')))
def g(x): return x
for k in ['rows_downloaded','rows_unique_specobjid','rows_unique_objid','rows_good_z','N_primary','N_filament_estimated','land_table2']: print(k, R[k])
print('NET LEAN'); [print(' ',k,v) for k,v in R['net_lean'].items()]
for a in ['align_spirals_all','align_ellipticals','align_all_galaxies']:
    print(a); [print(' ',k,v) for k,v in R[a].items()]
print('LOGIT', R['control_logit'])
o = R['overall']; print('OVERALL', {k:v for k,v in o.items() if k!='bands_about_axis'})
for b in o['bands_about_axis']: print('  band', b)
for L in ['shells_z','bins_mass','bins_size']:
    print(L)
    for r in L and R[L]:
        print('  range', r['range'], 'N', r['N'], 'mono', r['monopole'], 'amp', r['dipole_amp'], 'RA', r['dipole_ra'], 'Dec', r['dipole_dec'], 'p_dip', r['p_dipole'],
              'proj', r['dipole_projection_on_overall_axis'], 'p_proj', r['p_projection_two_sided'], 'p_ml', r['p_multipole'], 'mean_res', r['mean_residual'])
        print('     lean', r['net_lean_land'])
print('ROBUST'); [print(' ',k,v) for k,v in R['robustness'].items()]
