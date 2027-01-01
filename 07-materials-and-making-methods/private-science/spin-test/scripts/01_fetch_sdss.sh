#!/bin/bash
# Fetch Galaxy Zoo 1 (zooSpec) + SDSS spec z + photometry + MPA-JHU stellar mass from SkyServer DR16 (read-only SELECT), chunked by RA.
set -u
S="https://skyserver.sdss.org/dr16/SkyServerWS/SearchTools/SqlSearch"
cd "$(dirname "$0")/../data"
for lo in $(seq 0 5 355); do
 hi=$((lo+5)); out=gz1_ra${lo}.csv
 [ -s $out ] && grep -q specobjid $out && continue
 Q="select z.specobjid, z.objid, z.ra, z.dec, z.nvote, z.p_el, z.p_cw, z.p_acw, z.p_edge, z.p_dk, z.p_mg, z.p_cs, s.z as zspec, s.zWarning, p.petroR50_r, p.expAB_r, p.expPhi_r, p.petroMag_r, p.extinction_r, g.lgm_tot_p50 from zooSpec z left join SpecObj s on s.specobjid=z.specobjid left join PhotoObj p on p.objid=z.objid left join galSpecExtra g on g.specobjid=z.specobjid where z.ra>=$lo and z.ra<$hi"
 for t in $(seq 1 10); do
  code=$(curl -s --proto =https --max-redirs 0 --max-time 600 -G "$S" --data-urlencode "cmd=$Q" --data-urlencode "format=csv" -o $out.tmp -w "%{http_code} %{url_effective}")
  if [ "${code%% *}" = "200" ] && grep -q specobjid $out.tmp && ! grep -q ErrorCode $out.tmp; then mv $out.tmp $out; break; fi
  sleep 5
 done
 echo "$(date -Is) ra[$lo,$hi) try=$t http=${code%% *} rows=$(($(wc -l < $out)-2)) type=$(file -b $out)" >> ../scripts/fetch_log.txt
done
echo DONE >> ../scripts/fetch_log.txt
