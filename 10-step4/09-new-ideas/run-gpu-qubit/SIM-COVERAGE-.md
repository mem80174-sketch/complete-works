# SIM-COVERAGE 

CONFIDENTIAL. the project, sole inventor. Not filed, not sent, not paid, not published. Generated.

Registry sims: 513; ran OK: 512; errors: 0; run knobs: 136; unserved: 0; picks unserved: 0; **needs_sim = 0**. Unit tests: 119/119 pass.

## New sims
| Registry id | Serves |
|---|---|
| LIB-gpu_number_format_ | HGPUFMT1, HGPUOWNFMT1, HGPUFMTNET1, |
| LIB-gpu_memory_compare_ | HGPUMEMCMP1, HGPUFAM1, |
| LIB-gpu_short_route_ | HGPUELC1, HGPUOPT1, HGPUWAV1, HGPURADIO1, HGPUMW1, |
| LIB-gpu_superunit_ | HGPUSUPERPATH1, HGPUSUPERUNIT1, HGPURACKREDUCE1, HGPUUNIT1, HGPURACK1, HGPUHOST1, |
| LIB-gpu_isa_path_ | HGPUISA1, HGPUNAT1, HGPUCUDA1, HGPUSWCMB1, HGPUSWCHG1, HGPUEXCL1, |
| LIB-gpu_own_processor_ | HGPUOWN1, HGPUSM1, HGPUTENSOR1, HGPURASTER1, HGPUIMPROVE1, HGPUGFX1, HGPUCMP1, HGPUTIER1, HGPUFILE1, HGPUSECR1, HGPUMILRDY1, |
| LIB-qubit_modality_compare_ | HQUBITBUILD1, HQUBITTRAP1, HQUBITPHOT1, |
| LIB-qubit_qec_overhead_ | HQUBITQEC1, HQUBITCVE1, |
| LIB-qubit_ion_vacuum_ | HQUBITPRES1, HQUBITCVE1, HQUBITMAT1, HQUBITMED1, |
| LIB-qubit_array_layout_ | HQUBITMOD1, HQUBITSWISS1, HQUBITHEX1, HQUBITRIDE1, HQUBITBOX1, |
| LIB-qubit_cold_stage_ | HQUBITCOLD1, HQUBITWARM1, HQUBITTOG1, HQUBITA9R1, |
| LIB-qubit_selffeed_ | HQUBITSELFFEED1, |
| LIB-qubit_hold_trap_ | HQUBITHOLD1, HQUBITEFLIP1, HQUBITRO1, |
| LIB-qubit_show_scale_ | HQUBITSHOW1, HQUBITCIV1, HQUBITEFLIP1, HQUBITRO1, |
| LIB-qubit_own_device_ | HQUBITOWN1, |
| LIB-gpu_qubit_cross_ | HCROSS2, HSYLCTL1, |

## Every new knob -> sim
| Knob | Sim(s) |
|---|---|
| HGPUOWN1 | gpu_own_processor_ |
| HGPUISA1 | gpu_isa_path_ |
| HGPUSM1 | gpu_own_processor_ |
| HGPUTENSOR1 | gpu_own_processor_ |
| HGPURASTER1 | gpu_own_processor_ |
| HGPUIMPROVE1 | gpu_own_processor_ |
| HGPUFMT1 | gpu_number_format_ |
| HGPUOWNFMT1 | gpu_number_format_ |
| HGPUFMTNET1 | gpu_number_format_ |
| HGPUMEMCMP1 | gpu_memory_compare_ |
| HGPUELC1 | gpu_short_route_ |
| HGPUOPT1 | gpu_short_route_ |
| HGPUWAV1 | gpu_short_route_ |
| HGPURADIO1 | gpu_short_route_ |
| HGPUMW1 | gpu_short_route_ |
| HGPUHOST1 | gpu_superunit_ |
| HGPUFAM1 | gpu_memory_compare_ |
| HGPUSUPERPATH1 | gpu_superunit_ |
| HGPUUNIT1 | gpu_superunit_ |
| HGPURACK1 | gpu_superunit_ |
| HGPUSUPERUNIT1 | gpu_superunit_ |
| HGPURACKREDUCE1 | gpu_superunit_ |
| HGPUGFX1 | gpu_own_processor_ |
| HGPUCMP1 | gpu_own_processor_ |
| HGPUEXCL1 | gpu_isa_path_ |
| HGPUTIER1 | gpu_own_processor_ |
| HGPUNAT1 | gpu_isa_path_ |
| HGPUCUDA1 | gpu_isa_path_ |
| HGPUSWCMB1 | gpu_isa_path_ |
| HGPUSWCHG1 | gpu_isa_path_ |
| HGPUFILE1 | gpu_own_processor_ |
| HGPUSECR1 | gpu_own_processor_ |
| HGPUMILRDY1 | gpu_own_processor_ |
| HQUBITOWN1 | qubit_own_device_ |
| HQUBITBUILD1 | qubit_modality_compare_ |
| HQUBITTRAP1 | qubit_modality_compare_ |
| HQUBITPRES1 | qubit_ion_vacuum_ |
| HQUBITCVE1 | qubit_qec_overhead_, qubit_ion_vacuum_ |
| HQUBITEFLIP1 | qubit_hold_trap_, qubit_show_scale_ |
| HQUBITQEC1 | qubit_qec_overhead_ |
| HQUBITCOLD1 | qubit_cold_stage_ |
| HQUBITMOD1 | qubit_array_layout_ |
| HQUBITSWISS1 | qubit_array_layout_ |
| HQUBITHEX1 | qubit_array_layout_ |
| HQUBITWARM1 | qubit_cold_stage_ |
| HQUBITRIDE1 | qubit_array_layout_ |
| HQUBITBOX1 | qubit_array_layout_ |
| HQUBITTOG1 | qubit_cold_stage_ |
| HQUBITA9R1 | qubit_cold_stage_ |
| HQUBITSHOW1 | qubit_show_scale_ |
| HQUBITPHOT1 | qubit_modality_compare_ |
| HQUBITRO1 | qubit_hold_trap_, qubit_show_scale_ |
| HQUBITMAT1 | qubit_ion_vacuum_ |
| HQUBITMED1 | qubit_ion_vacuum_ |
| HQUBITCIV1 | qubit_show_scale_ |
| HQUBITHOLD1 | qubit_hold_trap_ |
| HQUBITSELFFEED1 | qubit_selffeed_ |
| HSYLCTL1 | gpu_qubit_cross_ |