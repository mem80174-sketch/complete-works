# SOURCES - private galaxy-spin test (hypothesis #1, lopsided space)

All access on Dec 11, 2026 (between about 1:27 AM and), scripted HTTPS only (curl --proto =https, no redirects followed). Nothing was signed into, nothing was submitted beyond read-only SELECT queries.

## Downloaded / queried

| # | URL | What | Rows / result |
|---|-----|------|---------------|
| 1 | https://data.galaxyzoo.org/ | Galaxy Zoo data index page (read only to find the GZ1 table) | page read; the GZ1 table files are hosted on galaxy-zoo-1.s3.amazonaws.com, which is NOT an allowed host, so they were not downloaded |
| 2 | https://skyserver.sdss.org/dr16/SkyServerWS/SearchTools/SqlSearch (GET, format=csv) | SQL: `select count(*) n, count(distinct objid) nobj from zooSpec` | n = 667944, distinct objid = 664308 |
| 3 | same endpoint, 72 queries chunked by RA in 5 degree steps (0-5, 5-10, ... 355-360) | SQL: `select z.specobjid, z.objid, z.ra, z.dec, z.nvote, z.p_el, z.p_cw, z.p_acw, z.p_edge, z.p_dk, z.p_mg, z.p_cs, s.z as zspec, s.zWarning, p.petroR50_r, p.expAB_r, p.expPhi_r, p.petroMag_r, p.extinction_r, g.lgm_tot_p50 from zooSpec z left join SpecObj s on s.specobjid=z.specobjid left join PhotoObj p on p.objid=z.objid left join galSpecExtra g on g.specobjid=z.specobjid where z.ra>=LO and z.ra<HI` | 671118 rows total (667944 unique specobjid; the extra rows are join duplicates, removed in the script). Files data/gz1_ra*.csv, all checked as plain ASCII text with `file`. Per-chunk counts in scripts/fetch_log.txt (some chunks are 0 rows: RA gaps in the SDSS footprint) |
| 4 | https://skyserver.sdss.org/dr16/... (same endpoint) | 3 small probe queries (top 2/3 rows, a count) while building the query | 2 rows; 630739 count of zooSpec joined to SpecObj; one returned an error (bad column name) |
| 5 | https://arxiv.org/pdf/0803.3247 | Land et al. 2008, MNRAS 388, 1686 (paper text, for the bias numbers) | PDF, 8 pages, converted to text locally with pdftotext; kept in /tmp only |

zooSpec in SDSS DR16 is the Galaxy Zoo 1 spectroscopic-sample table of Lintott et al. 2011 (MNRAS 410, 166): vote fractions P_EL, P_CW, P_ACW, P_EDGE, P_DK, P_MG, P_CS. galSpecExtra is the MPA-JHU stellar-mass table (lgm_tot_p50 = median log10 stellar mass, solar masses).

## Tried and not available

| URL | Result |
|-----|--------|
| https://cdsarc.cds.unistra.fr/ftp/J/MNRAS/410/166/ReadMe | 404 |
| https://cdsarc.cds.unistra.fr/ftp/J/MNRAS/438/3465/ReadMe (Tempel et al. 2014 filaments) | 404 |
| https://cdsarc.cds.unistra.fr/viz-bin/ReadMe/J/MNRAS/438/3465 | 404 |
| https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-source=J/MNRAS/438/3465&-meta.all&-out.max=0 | 404 |
| https://cdsarc.cds.unistra.fr/ftp/J/MNRAS/438/3465/ | 404 |
| https://cdsarc.cds.unistra.fr/ftp/I/239/ReadMe and https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-source=I/239/hip_main&-out.max=2 (control check) | 404 |
| https://vizier.u-strasbg.fr/viz-bin/asu-tsv?-source=J/MNRAS/438/3465&-out.max=2 and https://cdsarc.u-strasbg.fr/ftp/J/MNRAS/438/3465/ReadMe | 404 (no redirect) |
| https://vizier.cds.unistra.fr/ | 200, a notice page (updated Nov 09, 2026) saying CDS is having a cybersecurity incident and VizieR in Strasbourg is degraded; it lists mirrors at other hosts (IDIA, CfA Harvard, NAOJ, China-VO), which are not on the allowed list, so they were not used |
| https://irsa.ipac.caltech.edu/ | 302 to /frontpage/ (same host); not needed further, IRSA does not host the Tempel catalogue |

Because of this, the Tempel et al. 2014 filament catalogue could not be fetched; the filament directions used here are my own estimate from the SDSS galaxy positions (see RESULTS.md, Methods).
