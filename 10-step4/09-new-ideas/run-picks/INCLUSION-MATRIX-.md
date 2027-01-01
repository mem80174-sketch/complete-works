# Inclusion matrix — (all the, adopted-by-pick; every mode selectable)

| Key | Pick / extra | Sim | GPU | Qubit | Families |
|---|---|---|---|---|---|
| HPICKSC1 / PICK--SC1 | dual-use chamber | pick1_link_modes | ✔ | ✔ | ✔ |
| HLINKINTER1, HLINKLINK1, HLINKADJ1, HLINKGAPE1, HLINKGAPF1 | interlock / link / adjacent / gap-empty / gap-filled | pick1_link_modes | ✔ | ✔ | ✔ |
| HPICKSC2 / PICK--SC2 | capped pocket buffer | pick2_buffer_dimples (+ pocket_buffer_cells_) | ✔ | ✔ | ✔ |
| HDIMPLE1, HDIMPLEOFF1 | dimples / smooth | pick2_buffer_dimples | ✔ | ✔ (outer jacket only) | ✔ |
| HPICKSC3 / PICK--SC3 | hold-until-change reads | pick3_traffic_light | ✔ | ✔ | ✔ |
| HTRAFFIC1, HTRAFFICOFF1 | traffic light / two-state | pick3_traffic_light | ✔ | ✔ | ✔ |
| HPICKSC4 / PICK--SC4, HONEUNIT1 | one pack per super unit / all-one-unit | pick4_one_pack | ✔ | ✔ | ✔ |
| HPACKRACK1, HPACKSTACK1, HPACKWALL1, HPACKFLOOD1 | rack / stacks / container-wall / flooded-gel | pick4_one_pack | ✔ | ✔ | ✔ |
| HPICKSC5 / PICK--SC5, HFOLDNON1, HFOLDMIX1 | folded / non-folded / sections-all-hybrids | pick5_fold_mix (+ gpu_block_shapes_) | ✔ | ✔ (wiring only) | ✔ |
| (all five) | applied everywhere | picks_everywhere_ | ✔ | ✔ | ✔ |

All 21 new knobs are in the combine (222 knobs), scored two-way against 2,111 items.
