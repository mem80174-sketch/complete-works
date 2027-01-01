import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model import *
A=load('006'); C=load('007'); c6=load('comb6')
out=dict(
 sealed_layer_overhead_budget_W=c6['gain_vs_resonant']*c6['base_resonant_W'],
 medium_conductivity_needed=C['breakeven_k_fins'],
 housing_wall_sweep=C['wall'],
 gel_sweep=C['gel'],
 civilian_nuclear_conceptual_site_kW=load('comb7')['combined']['total_kW'])
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'private_results.json'),'w'),indent=1)
