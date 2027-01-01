src=open('sims_.py').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)>=1,a[:60]
    src=src.replace(a,b)
rep("mat = th['options']['shell + index-matched clear liquid/gel (n = shell)']['after_20_best']","mat = th['options']['shell + index-matched clear liquid/gel (n = shell)']['after_20_best_1.55um']; gas20 = th['options']['hollow shell, gas fill (n 1.0)']['after_20_best_1.55um']; sol20 = th['options']['solid clear ball']['after_20_best_1.55um']")
rep("{'direction': 'STRONGER (new body options: an index-matched liquid/gel-filled shell halves the surface count; a gas shell is a weak lens)', 'confidence': 'LOW', 'depends_on': 'clear payload/fill + AR coatings; dead if opaque or uncoated beyond ~10 carriers',",
    "{'direction': 'UNCHANGED (low): the new liquid/gel-fill body options FAIL on fill absorption (matched organic fill leaves %.1e over 20 carriers at 1.55 um); the surviving bodies are the clear solid ball (%.3f) and the thin gas shell (%.3f), both already inside the earlier mode' % (mat, sol20, gas20), 'confidence': 'LOW', 'depends_on': 'clear body (glass or gas shell) + AR coatings; short hops (<= ~10-20 carriers); dead if opaque or uncoated',")
rep("'on_paper': '%.3f survival over 20 carriers at 0.2%% AR with the matched-liquid shell' % mat}","'on_paper': '%.3f (solid clear ball) / %.3f (gas shell) survival over 20 carriers at 0.2%% AR, 1.55 um' % (sol20, gas20)}")
rep("'1 through-clear carrier': {","'1 through-clear carrier': {")
# drag extra rows + text
rep("extra=((20.0, 0.1, 40.0), (20.0, 1.0, 100.0))","extra=((20.0, 0.1, 40.0), (20.0, 1.0, 300.0))")
rep("extra rows: 0.1 atm tunnel at 40 m/s and 100 m/s in air.","extra rows: 0.1 atm tunnel at 40 m/s and 300 m/s in air.")
# hop wording
rep("the wall keeps carriers inside (P_inside %.2f) and raises the catch estimate to ~%.2f, but at %.2f bounces per hop it cannot settle anything","only %.0f %% of the carriers miss the wall entirely (the other %.0f %% touch it and are redirected, never lost); that raises the catch estimate to ~%.2f, but at %.2f bounces per hop it cannot settle anything")
rep("rows[0]['P_catch_no_wall'], rows[0]['P_inside_halfpipe'], rows[0]['P_catch_with_wall_est']","rows[0]['P_catch_no_wall'], 100 * rows[0]['P_inside_halfpipe'], 100 * (1 - rows[0]['P_inside_halfpipe']), rows[0]['P_catch_with_wall_est']")
# hybrids wording
rep("(x%.0f, bound)","(x%.2f, dilute-sphere bound; aligned or percolating flake networks at 30-50 % loading reach several W/mK: bench)")
open('sims_.py','w').write(src)
