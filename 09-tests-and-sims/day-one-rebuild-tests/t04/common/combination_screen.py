"""Screen of the full day-one set for pieces that physically bear on GEM or the three-tier interconnect."""
import csv, glob, os
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
files = sorted(glob.glob(os.path.join(BASE, 'dossiers', '*.md')) + glob.glob(os.path.join(BASE, 'private', '*.md')))
# screened in: number -> (applies to, reason, modeled where)
IN = {
 '001': ('interconnect', 'optical processor to memory links compete with the optical tier', 'interconnect optical rows'),
 '003': ('interconnect', 'multi lane paths inside a package share the same links', 'interconnect rows'),
 '006': ('both', 'control layer schedules traffic and cooling', 'noted: raises use toward limits, no change to link physics'),
 '007': ('GEM', 'flood and seal enclosures are the gel fill and seal method', 'GEM host'),
 '008': ('interconnect', 'optical processor core uses light paths', 'interconnect optical rows'),
 '009': ('interconnect', 'H tree links distribute data', 'interconnect rows'),
 '010': ('GEM', 'super cable power to reachable module groups replaces light power', 'GEM power delivery, wired share'),
 '011': ('GEM', 'crystal unit is the crystal computer GEM is compared with', 'baseline family'),
 '013': ('GEM', 'liquid cooling fin block sets the cold plate resistance', 'same cold plate on both sides'),
 '014': ('GEM', 'gel computing is the parent gel host', 'GEM versions'),
 '015': ('GEM', 'standalone gel module', 'GEM versions'),
 '016': ('interconnect', 'GEM gel cladding on copper', 'cladding model'),
 '017': ('interconnect', 'crystal hyperlink joins units', 'interconnect rows'),
 '020': ('GEM', 'chaos cooling paths change coolant side only', 'same cold plate on both sides'),
 '021': ('GEM', 'split cells could sit in a gel power body', 'power body, cell energy sets result'),
 '022': ('GEM', 'self refilling lanes move coolant', 'same cold plate on both sides'),
 '023': ('GEM', 'tiny seed lowers hot spots', 'noted, needs measurement'),
 '025': ('GEM', 'tamper protected potting is required in the Dec 14 design', 'no thermal effect'),
 '027': ('interconnect', 'tensor engine is a traffic source', 'no link physics change'),
 '030': ('interconnect', 'conical hub distributes data', 'interconnect rows'),
 '032': ('interconnect', 'compact negative exponent values cut bits', 'applied to both sides'),
 '033': ('both', 'roots and veins distribution and Flashpoints', 'applied to both sides'),
 '034': ('GEM', 'three tier links between modules', 'wave links, interconnect results'),
 '042': ('GEM', 'levitation core isolates vibration', 'shock model context'),
 '045': ('interconnect', 'prism face spacer', 'optical tier'),
 '077': ('GEM', 'salt cooling rejects heat from the loop', 'coolant side, both sides'),
 '095': ('GEM', 'vibration mount', 'shock model'),
 '111': ('GEM', 'hybrid battery and capacitor store is the power body baseline family', 'power body'),
 '116': ('GEM', 'super battery cells for a power body', 'power body'),
 '125': ('both', 'new materials in hosts', 'break even conductivity'),
 '126': ('GEM', 'fuel and power mixes feed the system', 'wall power, both sides'),
 '146': ('GEM', 'bond line paste or gel', 'baseline TIM'),
 '150': ('GEM', 'phase change heat store buffers bursts', 'noted: holds seconds of heat, both sides'),
 '151': ('GEM', 'aligned fibres carry heat', 'same role as graphite sheets'),
 '155': ('GEM', 'powder mounts damp shock', 'shock baseline'),
 '156': ('both', 'liquid metal heat and electrical path', 'break even conductivity'),
 '157': ('GEM', 'phase change store', 'noted'),
 '168': ('both', 'diamond replacement films as spreaders', 'spreader option, both sides'),
 '171': ('interconnect', 'superconductor wires remove resistance', 'noted: needs cold stage'),
 '172': ('interconnect', 'low cost conductors', 'copper kept as the choice'),
 '181': ('GEM', 'helium GEM craft uses GEM as structure', 'private, structural use'),
 '182': ('interconnect', 'noise detection on films', 'sensing only'),
}
PRIVATE_GROUPS = {'059', '127', '137', '138', '139', '140', '178', '179', '180', '183', '184', '186', '187'}
rows = []
for f in files:
    name = os.path.basename(f)[:-3]; n = name[:3]
    if n in IN:
        a, why, where = IN[n]; status = 'screened in'
    else:
        status = 'screened out'
        if n in PRIVATE_GROUPS or os.path.dirname(f).endswith('private'):
            a, why, where = 'none', 'private or sealed item with no heat, gel, shock or link path into these systems', ''
        elif '146' <= n <= '177':
            a, why, where = 'none', 'making method or media with no direct heat path, gel property or link role here beyond those screened in', ''
        else:
            a, why, where = 'none', 'engine and rocket items (102 to 104) act outside these systems and their heat does not enter the gel or the links; different job (vehicle, building, robot, marine, space, security, display or sensing) with no shared heat path or link', ''
    rows.append([n, name[4:], status, a, why, where])
with open(os.path.join(HERE, 'combination-screen.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['n', 'name', 'status', 'applies_to', 'reason', 'where_used']); w.writerows(rows)
print(len(rows), 'screened,', sum(r[2] == 'screened in' for r in rows), 'in')
