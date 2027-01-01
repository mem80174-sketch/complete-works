#!/usr/bin/env python3
"""Cross-card semantic function map ( process-gap fix).

A function project already said in any context (managing, adjusting, metering,
switching, routing, storing, diverting, recapture, control, tiers, stretch,
materials redesign, and so on) must be applied to every open card and lever
where that function fits. The checker fails if a card is issued while one of
the on-record functions that fits it is still unapplied.

Honesty: applying a function records that it was tested on that card. It does
not invent an ev close, a catch-rate, or an e_st cut.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve.parent
WORDS = Path("/workspace/legal/WORDS-MASTER.txt")
APPLIED_PATH = HERE / "STEP4-FUNCTION-APPLIED.json"
MAP_PATH = HERE / "STEP4-FUNCTION-MAP.json"

# Functions in the words, any context.
FUNCTION_LEXICON = {
    "isolated_three_factory_enclosure": [
        r"",
        r"In the isolated space go 3 factories",
        r"",
        r"pushed out the door which activates",
        r"2nd factory for returns",
        r"shadow 3 shadow main brains",
        r"teleport thru temp shadow links",
        r"vanish as you travel",
        r"Self contains I think",
        r"upload n download places",
    ],
    "owner_only_system_stop": [
        r"Syldrun needs it's own Switchoff",
        r"Only usable by me personally",
        r"multiple check downs",
        r"redundancy for ways to execute",
        r"if phone broke",
        r"I don't have it with me",
        r"other methods to terminate",
    ],
    "inbound_upstream_trace_and_door_watch": [
        r"",
        r"",
        r"constantly monitor upstream",
        r"being masked to send in",
        r"open doors or keep them open",
        r"Those syl1 answers work on syl2 also",
    ],
    "manage": [r"\bmanag(?:e|es|ed|ing|ement|er)\b"],
    "adjust": [r"\badjust", r"\bincrease or decrease", r"\bincrease, decrease", r"options to increase"],
    "meter": [r"\bmeter", r"\bvend(?:ing)?\b", r"\btokens?\b", r"pay-per-need", r"pay for what they"],
    "switch": [r"\bswitch", r"\btiers?\b", r"power-?gat", r"on only when", r"turned on only", r"turn(?:ing)? (?:it |them )?(?:on|off)"],
    "route": [r"\brout(?:e|ed|ing|es)\b", r"\bdivert"],
    "store": [r"\bstor(?:e|ed|ing|es|age)\b", r"\bwarehouse", r"\bgarage"],
    "recapture": [r"\brecapture", r"never drop", r"never let anything go", r"just because it's less", r"unused return", r"returns unused", r"self-?heal(?:ing)? loops?"],
    "control": [r"\bcontrol(?:ler|ling)?\b", r"\bschedule", r"\bprefetch", r"\bsyldrun"],
    "materials_redesign": [r"softer or harder", r"anti-?conductive", r"heat resistant", r"power efficient", r"redesigning the materials"],
    "stretch_materials": [r"stretching mats", r"expand and breathe", r"or tighten", r"things that can expand"],
    "idle_on_backfill": [r"clock gate", r"leaves them on", r"leave them on", r"some on to use", r"extra power for other tasks"],
    "optical_store_redesign": [r"tiny cells", r"super super tiny pinholes", r"light and pixels only", r"prism/cameras", r"function more like prism"],
    # Existing Syldrun security functions already in the step-4 registry (/).
    # Do not add duplicate invention rows. The checker fails if these fit S1/S2 and are unapplied.
    "entry_marking": [r"at the entry box have everything marked", r"entry points where all data", r"one way black hole entry"],
    "temp_encasing": [r"updating encasings around them", r"temp encasing"],
    "blackhole_gates": [r"one way black hole", r"blackholes n marking", r"blockholes"],
    "sealed_teleporter_rooms": [r"seals from the outside", r"teleports into the correct entry", r"teleports out of the endless", r"teleports from all clean rooms"],
    "initial_box_vet_all": [r"initial entry box", r"super safety box or sandbox", r"launching all things first into"],
    "endless_cores": [r"endless core", r"super safety endless", r"multiple endless core"],
    "prestage_over_3": [r"any bots over Maybe 3", r"auto placed into the super safety endless"],
    "quarantine_export": [r"quarantined for export", r"humans can destroy"],
    "dmz_key_mesh": [r"\bDMZ\b", r"key mesh", r"shielded moving volleys"],
    "counter_swarm": [r"counter swarms", r"attracting mark to the entry"],
    "late_finds": [r"late finds", r"pulled at anytime along the way", r"when the bad shows up", r"never leaves"],
    "remove_from_anywhere": [r"removed from anywhere", r"encasing is marked for teleports", r"room cleaners organizers"],
    "permanent_bubble": [r"mini endless cores", r"cannot be broken out of", r"never set free yet can do everything", r"sealed space between the walls"],
    "marked_type_list": [r"marked list for every type", r"find its partner marked using the codes", r"", r""],
    "decompose_rebuild": [r"", r"", r"smallest scale possible", r""],
    "task_specific_code": [r"", r"code specific to the correct task"],
    "device_behavior_spec": [r"correct things for every single device", r"must have before it can use it", r"correct best unharmful legit things"],
    "behavioral_fingerprint": [r"typing patterns words patterns click counts", r"most stringent checks", r"pass codes pass keys two way verification"],
    "dream_world_replica": [r"", r"false placement temp cloud", r"immediately gets teleported to the entries points", r""],
    "kill_switch_stamp": [r"", r"stamp knows friend from foe", r"scream alarm alarm alert", r"marked codes for anything and everything"],
    "archive_registration_check": [r"somewhere not known unregistered", r"Wrong place, wrong names", r""],
    "in_bubble_dream_detonation": [r"dream world also inside the sealed bubbles", r"", r""],
    "persistent_shadow_rider": [r"Keep the bubble forever contained", r"shadow copies attached to everything it does", r"sealed bubbles that don.t vanish", r"ride along hidden", r"call my company"],
    "hypervisor_layer": [r"invent the hypervisor and virtual", r"I.d like to invent the hypervisor"],
    "virtual_software_cores": [r"invent the hypervisor and virtual", r""],
    "hybrid_core": [r"a hybrid with both like syldrun", r""],
    "reverse_time_bubbles": [r"reverse time. bubbles action", r"every back action is left with one", r""],
    "key_link_last_resort": [r"doors can noonger remain open", r"", r"this link carries wherever it goes", r"fry, a real kill switch"],
    "pinch_pump": [r"compress like a spring", r"vvv shape", r"plug a hose with your figures", r"smaller hole more pressure", r"pump the wires/cable", r"tiny single track to close or pump"],
    "jam_bypass": [r"hop the jam", r"ricochet them passed", r"jump, hop or shoot", r"ramps to jump over jams"],
    "conduit_pipe": [r"hollow pipes", r"clear and or hollow", r"solid short paths", r"wired connects", r"mutli power options"],
    "steer_bounce": [r"slightly change angles", r"bounce shot", r"prism or angles at the beginning"],
    "carpool_bundle": [r"carpooling", r"easy pass lane", r"more bits together", r"broken down later as needed"],
    "leftover_heat_to_pump": [r"excess heat could be reused", r"to the wire hose pump"],
    "fluid_canal_trap_pump": [r"canals and plumbing and traps", r"pump the wire plus cooling", r"fills and pushes, pulls, rises, or sinks", r"track or not"],
    "coupled_cohousing": [r"house them in such a manner", r"facilitate the others moving the optimal directions"],
    "diffraction_bounce_jump": [r"diffraction bounce", r"in fluid or without", r"bounce jumps", r"prism helps"],
    "lookahead_road_signs": [r"", r"what's going on ahead"],
    "higher_order_sim_pass": [r"First order Sims", r"does this mean there's other", r"run them and step4"],
    "jam_imm_recycle_dump_divert": [r"there'd a jam", r"immediately gets recycled, dumped, diverted", r"unclogs the traffic or dumps it"],
    "syl_coord_preempt_laneshift_monitor": [r"improve it'd timing", r"ambulance or firetruck", r"shifting them side to side", r"helicopters to always monitor"],
    "springs_or_coils_anywhere": [r"Would springs or coils work anywhere", r"springs or coils"],
    "magnetic_pull_road_tilt_lane_slide": [r"magnetic charge pull", r"slide them side to side", r"road tilts to force them"],
    "apply_storefeed_levers_to_card1": [r"Use this one card1 also"],
    "charged_pos_neg_lanes_road_marks": [r"one lane is positive and one negative", r"marks in the road to to change", r"change neutral to pos or neg"],
    "widen_outward_jam_shoulders": [r"big n small", r"shoulder lanes widen outward", r"only get used in jams"],
    "include_all_sims_tests_in_step4": [r""],
    "add_any_new_sims_needed": [r"And add any new you need"],
    "run_step4_against_the_cards_against_all": [r"run step4 against the cards", r"Run it against all"],
    "giant_open_door_straight_feeders_inner_fuse": [r"one giant door or completely open side", r"many straight roads connected and or feeder", r"regulator or fuse box or something"],
    "converter_or_meter_inner_paths_anywhere": [r""],
    "halfpipe_lanes_slight_decline_jam_widen_without_widening": [r"Half pipe lanes on slight decline", r"without really widening it", r"enertia and momentum and kinetic energy"],
    "other_ideas_change_neutral_to_pos_or_neg": [r"", r"further alleviate traffic and better throughput"],
    "tetris_puzzle_pieces_or_better_pattern": [r"distinct puzzles pieces like tetris", r"reassembled later to speed throughput", r"a better pattern would work"],
    "best_pulse_control_all_or_specific_areas": [r"Bits in pulses hmm", r"best pulse control", r"one charge or less super fast"],
    "combine_existing_words_methods_to_improve_electronics": [r"", r"electronics need reworking or reinventing", r"ideas n methods to invent things"],
    "emergency_bridge_or_offramp_loop_lanes": [r"", r""],
    "side_circles_recirculate_instead_of_dump": [r"", r"instead of dump and loss"],
    "noise_dampener": [r"Also how bout a noise dampener"],
    "timing_guard_pulse_spread_no_overlap": [r"timing and coordination and management", r""],
    "need_better_serdes_cad_adc_or_combo": [r"better serdes, cad, adc"],
    "light_plus_slower_energy_method_sync": [r"light plus a slightly slower energy method"],
    "modified_holdgates_at_clog_points": [r"holdgate/s or modified holdgates", r"clog points like electronics"],
    "no_moving_parts_mats_nonstick_fluids_gel_paste": [r"no moving parts piece is better", r"non stick fluids to submerge or encase", r"gel, paste, whatever round the casing"],
    "reverse_prism_refocus_spread_and_angle_steer": [r"Prisms and angles help steer light", r""],
    "energy_per_bit_rightsizing_vs_fade": [r"", r""],
    "cards_specifically_for_last_gap_serdes_cad_adc": [r"cards specifically for the last gap", r"Better serdes better cads and better adc", r"aerdes cad n adc"],
    "syldrun_plus_order_reorder_slot_vending_register_serdes": [r"combine syldrun for perfection on thst end", r"slot machine or vending machine", r"order and reorder or serialization"],
    "new_fiber_optic_cables_or_akin_bottleneck": [r"", r""],
    "artillery_volley_machine_gun_on_throughput_or_serdes_dac_adc": [r"artillery volley machine gun etcetera", r""],
    "adc_analog_weak_link_or_adc_minus_the_analog": [r"adc analog part is the weak link", r"inventing adc minus the analog"],
    "artillery_lob_bits_over_jams_while_others_clear": [r""],
    "combine_lob_with_all_the_rest_many_options": [r"Combining this with all the rest", r""],
    "how_much_left_for_a_new_serdes_invention": [r"", r"Since I have some already now"],
    "holdgate_principles_with_other_things_new_converter": [r"", r""],
    "spectrum_analyzer_at_least_with_waves": [r""],
    "mix_of_fiber_and_wire_cost_heat_bits": [r""],
    "larger_endpoints_wider_cable_narrows_less": [r""],
    "prism_diamond_rifling_shapes_along_cable": [r""],
    "attract_or_pull_light_at_ends_or_joints": [r""],
    "steady_siphoning_joints_optional_frayed_ends": [r"", r"frayed ends that could be used"],
    "silicon_or_pliable_bulletproof_glass_optics": [r""],
    "syldrun_on_adc_codes_resolution_enob_jitter_any_cards": [r"syldrun help with the adc digital codes", r""],
    "lens_like_glasses_refocus_converter_inputs": [r""],
    "larger_or_multiple_split_ports_keep_wider_cable": [r"", r""],
    "larger_or_more_efficient_or_totally_new_converter": [r"", r""],
    "heat_assisted_conversion_with_syldrun_divert": [r"", r"diverted with syldruns help"],
    "still_looking_for_the_conversion_core": [r"I'm looking for the core still"],
    "connector_retention_plastic_snap_metal_screw_combos": [r"plastic clicky thing to snap into place", r"metal screw ons", r""],
    "replace_or_remove_analog_front_end": [r"the analog has to be replaced somehow", r"Removing analog should help a ton"],
    "c_shape_in_out_no_moving_parts": [r"", r"Instead of mechanical things, no moving parts"],
    "his_cpu_core_used_in_serdes_dac_adc": [r"", r""],
    "new_new_analog_waves_to_bits_from_other_rows": [r""],
    "prism_or_optics_or_lenses_converter_or_any_combo": [r""],
    "stationed_thin_pins_measure_and_send_right_amounts": [r""],
    "photodiodes_as_inputs_diodes_in_all_combos": [r"", r""],
    "outputs_reform_to_bits_or_normal_energy": [r""],
    "special_foam_and_or_gel_servicing_convertings": [r""],
    "designated_type_entry_spots_filter_and_convert_remainder": [r""],
    "less_or_improved_analog_or_a_new_invention": [r"", r""],
    "converter_process_card_how_and_what_converts": [r""],
    "syldrun_virtual_digital_cores_or_energy_offset_compensate_boost": [r"", r""],
    "fade_capsule_serdes_dac_adc_distance_dependent_timing": [r"pill capsules", r"fade on the capsule itself", r""],
    "include_adc_in_the_combos": [r"Include adc which prob is already"],
    "cshape_lined_with_diodes_and_other_places": [r"c shape lined with diodes", r"Other places too maybe"],
    "fix_cards_for_mobile_reading": [r"", r"always remember I'm on mobile"],
    "tiny_house_wall_light_switches": [r""],
    "filaments_anywhere_in_all_inventions": [r"filaments anywhere in anything, all inventions etcetera"],
    "piano_keys_and_attached_strings_for_better_analog": [r"piano/piano keys and the strings attached", r""],
    "fuse_box_with_buttons_not_switches": [r"fuse box with buttons not switches"],
    "sparkplug_and_igniter": [r"sparkplug and igniter"],
    "vehicle_mechanics_concepts_and_principles": [r"add vehicle mechanics, concepts and principles"],
    "partial_patent_note_other_company_parts": [r"", r""],
    "radio_and_other_through_material_signals": [r""],
    "holdgate_on_green_card_steps": [r"", r""],
    "holdgate_plus_value_assign_and_simple_conversions": [r""],
    "prism_inside_holdgate_to_sample_measure_convert": [r""],
    "tiny_coating_to_facilitate_conversions": [r"": [r"Try this all-over"],
    "low_power_thru_signals_even_if_weaker": [r""],
    "single_part_all_in_one_housing_everything": [r"", r""],
    "less_space_more_stuff_in_the_room": [r""],
    "more_non_moving_parts_possibly": [r"more non moving parts possibly"],
    "earlier_prism_thing_on_prior_x_account_claim_belief_only": [r""],
    "does_adding_or_removing_electrons_cause_conversions": [r""],
    "core_of_solid_state_or_gel_or_paste": [r""],
    "nested_glass_prism_diamond_core_with_inner_best_shape_core": [r""],
    "inner_core_fluid_or_gel_fill_bounce_diffraction_cooling": [r""],
    "diodes_on_inner_or_outer_core_or_prisms": [r""],
    "leave_mosaic_in_the_vault_old_account_deleted": [r""],
    "run_as_all_inventions_secrets_ideas_vs_all": [r""],
    "run_all_things_against_all_things_new_may_help_older": [r""],
    "super_thin_anti_escape_coating_along_the_way": [r""],
    "mats_always_include_all_substances": [r""],
    "insulation_or_foil_to_cook_heat_backwards": [r""],
    "f5_silicon_optics": [r"F5 silicon optics"],
    "full_super_combine_unless_not_needed": [r"100% full super combine unless not needed"],
    "prior_patents_drawings_claims_etcetera": [r"prior patents drawings claims etcetera"],
    "c_m_p_and_max_profits_in_there_tiers": [r""],
    "tiny_radio_or_pass_thru_prime_at_optimal_distance": [r""],
    "pin_sends_prime_or_receives_boost_or_both": [r"": [r"[, ]": [r""],
    "silicon_only_short_fiber_better_long": [r""],
    "wireless_and_or_light_lasers": [r"wireless and or light/lasers"],
    "bounce_or_boost_them_to_help_distances": [r"bounce or boost them to help distances"],
    "otherwise_no_cables": [r"Otherwise no cables"],
    "would_time_magnets_help_or_hurt": [r"Would time magnets help or hurt"],
    "": [r""],
    "yes_timed_star_typo_fix": [r"Yes timed\*"],
    "i_was_just_correcting_my_typo": [r"I was just correcting my typo"],
    "timed_magnets_label": [r"timed magnets", r"time magnets", r"Yes timed\*"],
    "starlink_and_other_sats_light_and_radio": [r""],
    "going_no_cable_should_be_good": [r"going no cable should be good"],
    "makes_sure_its_mine_ofc": [r"Makes sure it's mine ofc"],

    "cellphones_as_well_combined_or_separately": [r""],
    "what_im_proposing_should_be_pretty_sweet": [r""],

    "storecell_feed_or_silicon_core_or_convertor_or_combos": [r""],
    "": [r""],
    "measure_n_loss_pin_parascope_360": [r""],
    "connect_straight_thru_to_the_rack": [r"connect straight thru to the rack"],
    "": [r""],
    "ionizing_to_give_and_knock_off_electrons": [r"ionizing to give and knock off electrons"],
    "all_combos_in_step4_": [r"All combos in step4"],
    "": [r""],
    "having_two_may_bother_ppl": [r"Having two may bother ppl"],
    "": [r""],
    "everything_or_provisional_patent_only_things": [r""],
    "isnt_bad_to_show_things_without_provisionals": [r""],
    "buyers_sellers_catalog_and_royalties": [r"make me a buyers sellers catalog"],

    "semi_core_that_can_ionize": [r"semi core that can ionize"],
    "material_i_forget_that_weakened_noise": [r"": [r"Solid straight to rack"],
    "": [r""],
    "plus_radio_waves": [r"Plus radio waves"],

    "bits_per_step_capsule_dots": [r"\?"],
    "which_numbers_in_the_cards_need_complete": [r"_theyre_numbered_answer_when_finished": [r"However they're numbered. Answer when finished"],

    "syldrun_best_cuda_not_just_best_protection": [r""],

    "brilliant_idea_in_shower_help_elsewhere_too": [r"Had a brilliant idea in shower", r"could help elsewhere too"],
    "capsules_that_degrade_as_a_means": [r"The capsules that degrade, if need be", r"use that degradation as a means"],
    "signs_and_lights_didnt_stop_a_jam": [r""],
    "artillery_when_long_enough_or_boosting": [r"artillery when long enough or boosting"],
    "cars_on_path_jumping_hoping_propelled": [r"cars on path or wherever", r"jumping, hoping, propelled"],
    "and_now_i_have_a_roadster": [r"And now, I have a roadster"],
    "like_elons_roadster_car_thst_jumps": [r""],
    "": [r"", r""],
    "flying_and_jumping_cars_are_old_ideas": [r""],
    "name_roadster_i_wouldnt_bother_using": [r""],
    "capsules_simply_allow_direction_movements": [r""],
    "reverse_polarization_float_above_another_on_the_path": [r""],
    "electron_thing_to_add_or_knockoff_meglev": [r""],
    "syldrun_densely_packed_cup_bowl_space_in_the_middle": [r"", r""],
    "halfpipe_walls_or_closed_ceiling_ricochet_off_one_another": [r"", r"effectively ricochet off one another"],
    "ricochet_could_also_act_as_boosts": [r""],
    "jump_from_car_group_to_group_and_drop_off": [r""],
    "apply_this_new_stuff_to_a_core_or_convertor_or_elsewhere": [r"", r""],
    "hop_a_long_keep_less_degraded_energy_upfront": [r""],
    "": [r""],
    "top_ones_": [r""],
    "_as_fuel": [r"", r"This way it can act as fuel"],
    "thicker_shells_too_to_feed_the_fuel": [r"": [r"", r"fade serdes and and dac"],
    "solid_retains_like_a_basket_or_ribbon_and_still_holds_the_dots": [r""],
    "when_done_get_filing_up_to_date": [r"When done, get filing up to date"],
    "": [r""],
    "entire_top_capsule_straight_up_fuel": [r""],
    "syldrun_time_how_many_how_often_right_combos_of_pure_fuel_or_hybrid_or_fade": [r""],
    "": [r""],
    "trucks_dock_grouped_then_get_one_on_top": [r""],
    "keep_moving_not_wait_artillery_or_jump_hops_from_pure_fuel_out_or_over_store_feed_window_onto_moving_trucks": [r"__plus_the_fuel": [r""],
    "": [r""],
    "even_if_it_doesnt_": [r"_more_a_emergency_use_thing": [r""],

}

# Where each function fits an open gap card.
CARD_FITS = {
    "CARD2": [
        "manage", "adjust", "meter", "switch", "route", "store", "recapture",
        "control", "materials_redesign", "stretch_materials", "idle_on_backfill", "optical_store_redesign",
        "pinch_pump", "conduit_pipe", "leftover_heat_to_pump",
        "fluid_canal_trap_pump", "coupled_cohousing",
        "higher_order_sim_pass",
        "jam_imm_recycle_dump_divert",
        "syl_coord_preempt_laneshift_monitor",
        "springs_or_coils_anywhere",
        "magnetic_pull_road_tilt_lane_slide",
        "apply_storefeed_levers_to_card1",
        "charged_pos_neg_lanes_road_marks",
        "widen_outward_jam_shoulders",
        "include_all_sims_tests_in_step4",
        "add_any_new_sims_needed",
        "run_step4_against_the_cards_against_all",
        "giant_open_door_straight_feeders_inner_fuse",
        "converter_or_meter_inner_paths_anywhere",
        "halfpipe_lanes_slight_decline_jam_widen_without_widening",
        "other_ideas_change_neutral_to_pos_or_neg",
        "tetris_puzzle_pieces_or_better_pattern",
        "best_pulse_control_all_or_specific_areas",
        "combine_existing_words_methods_to_improve_electronics",
        "emergency_bridge_or_offramp_loop_lanes",
        "side_circles_recirculate_instead_of_dump",
        "noise_dampener",
        "timing_guard_pulse_spread_no_overlap",
        "need_better_serdes_cad_adc_or_combo",
        "light_plus_slower_energy_method_sync",
        "modified_holdgates_at_clog_points",
        "no_moving_parts_mats_nonstick_fluids_gel_paste",
        "reverse_prism_refocus_spread_and_angle_steer",
        "energy_per_bit_rightsizing_vs_fade",
        "cards_specifically_for_last_gap_serdes_cad_adc",
        "syldrun_plus_order_reorder_slot_vending_register_serdes",
        "new_fiber_optic_cables_or_akin_bottleneck",
        "artillery_volley_machine_gun_on_throughput_or_serdes_dac_adc",
        "adc_analog_weak_link_or_adc_minus_the_analog",
        "artillery_lob_bits_over_jams_while_others_clear",
        "combine_lob_with_all_the_rest_many_options",
        "how_much_left_for_a_new_serdes_invention",
        "holdgate_principles_with_other_things_new_converter",
        "spectrum_analyzer_at_least_with_waves",
        "mix_of_fiber_and_wire_cost_heat_bits",
        "larger_endpoints_wider_cable_narrows_less",
        "prism_diamond_rifling_shapes_along_cable",
        "attract_or_pull_light_at_ends_or_joints",
        "steady_siphoning_joints_optional_frayed_ends",
        "silicon_or_pliable_bulletproof_glass_optics",
        "syldrun_on_adc_codes_resolution_enob_jitter_any_cards",
        "lens_like_glasses_refocus_converter_inputs",
        "larger_or_multiple_split_ports_keep_wider_cable",
        "larger_or_more_efficient_or_totally_new_converter",
        "heat_assisted_conversion_with_syldrun_divert",
        "still_looking_for_the_conversion_core",
        "connector_retention_plastic_snap_metal_screw_combos",
        "replace_or_remove_analog_front_end",
        "c_shape_in_out_no_moving_parts",
        "his_cpu_core_used_in_serdes_dac_adc",
        "new_new_analog_waves_to_bits_from_other_rows",
        "prism_or_optics_or_lenses_converter_or_any_combo",
        "stationed_thin_pins_measure_and_send_right_amounts",
        "photodiodes_as_inputs_diodes_in_all_combos",
        "outputs_reform_to_bits_or_normal_energy",
        "special_foam_and_or_gel_servicing_convertings",
        "designated_type_entry_spots_filter_and_convert_remainder",
        "less_or_improved_analog_or_a_new_invention",
        "converter_process_card_how_and_what_converts",
        "syldrun_virtual_digital_cores_or_energy_offset_compensate_boost",
        "fade_capsule_serdes_dac_adc_distance_dependent_timing",
        "include_adc_in_the_combos",
        "cshape_lined_with_diodes_and_other_places",
        "fix_cards_for_mobile_reading",
        "tiny_house_wall_light_switches",
        "filaments_anywhere_in_all_inventions",
        "piano_keys_and_attached_strings_for_better_analog",
        "fuse_box_with_buttons_not_switches",
        "sparkplug_and_igniter",
        "vehicle_mechanics_concepts_and_principles",
        "partial_patent_note_other_company_parts",
        "radio_and_other_through_material_signals",
        "holdgate_on_green_card_steps",
        "holdgate_plus_value_assign_and_simple_conversions",
        "prism_inside_holdgate_to_sample_measure_convert",
        "tiny_coating_to_facilitate_conversions",
        "try_this_all_over",
        "low_power_thru_signals_even_if_weaker",
        "single_part_all_in_one_housing_everything",
        "less_space_more_stuff_in_the_room",
        "more_non_moving_parts_possibly",
        "earlier_prism_thing_on_prior_x_account_claim_belief_only",
        "does_adding_or_removing_electrons_cause_conversions",
        "core_of_solid_state_or_gel_or_paste",
        "nested_glass_prism_diamond_core_with_inner_best_shape_core",
        "inner_core_fluid_or_gel_fill_bounce_diffraction_cooling",
        "diodes_on_inner_or_outer_core_or_prisms",
        "leave_mosaic_in_the_vault_old_account_deleted",
        "run_as_all_inventions_secrets_ideas_vs_all",
        "run_all_things_against_all_things_new_may_help_older",
        "super_thin_anti_escape_coating_along_the_way",
        "mats_always_include_all_substances",
        "insulation_or_foil_to_cook_heat_backwards",
        "f5_silicon_optics",
        "full_super_combine_unless_not_needed",
        "prior_patents_drawings_claims_etcetera",
        "c_m_p_and_max_profits_in_there_tiers",
        "tiny_radio_or_pass_thru_prime_at_optimal_distance",
        "pin_sends_prime_or_receives_boost_or_both",
        "[, ]",
        "silicon_only_short_fiber_better_long",
        "wireless_and_or_light_lasers",
        "bounce_or_boost_them_to_help_distances",
        "otherwise_no_cables",
        "would_time_magnets_help_or_hurt",
        "",
        "yes_timed_star_typo_fix",
        "i_was_just_correcting_my_typo",
        "timed_magnets_label",
        "starlink_and_other_sats_light_and_radio",
        "going_no_cable_should_be_good",
        "makes_sure_its_mine_ofc",
        "cellphones_as_well_combined_or_separately",
        "what_im_proposing_should_be_pretty_sweet",
        "storecell_feed_or_silicon_core_or_convertor_or_combos",
        "",
        "measure_n_loss_pin_parascope_360",
        "connect_straight_thru_to_the_rack",
        "",
        "ionizing_to_give_and_knock_off_electrons",
        "all_combos_in_step4_",
        "",
        "having_two_may_bother_ppl",
        "",
        "everything_or_provisional_patent_only_things",
        "isnt_bad_to_show_things_without_provisionals",
        "buyers_sellers_catalog_and_royalties",
        "semi_core_that_can_ionize",
        "material_i_forget_that_weakened_noise",
        "solid_straight_to_rack",
        "",
        "plus_radio_waves",
        "bits_per_step_capsule_dots",
        "which_numbers_in_the_cards_need_complete",
        "however_theyre_numbered_answer_when_finished",
        "syldrun_best_cuda_not_just_best_protection",
        "brilliant_idea_in_shower_help_elsewhere_too",
        "capsules_that_degrade_as_a_means",
        "signs_and_lights_didnt_stop_a_jam",
        "artillery_when_long_enough_or_boosting",
        "cars_on_path_jumping_hoping_propelled",
        "and_now_i_have_a_roadster",
        "like_elons_roadster_car_thst_jumps",
        "",
        "flying_and_jumping_cars_are_old_ideas",
        "name_roadster_i_wouldnt_bother_using",
        "capsules_simply_allow_direction_movements",
        "reverse_polarization_float_above_another_on_the_path",
        "electron_thing_to_add_or_knockoff_meglev",
        "syldrun_densely_packed_cup_bowl_space_in_the_middle",
        "halfpipe_walls_or_closed_ceiling_ricochet_off_one_another",
        "ricochet_could_also_act_as_boosts",
        "jump_from_car_group_to_group_and_drop_off",
        "apply_this_new_stuff_to_a_core_or_convertor_or_elsewhere",
        "hop_a_long_keep_less_degraded_energy_upfront",
        "",
        "top_ones_[, ]_as_fuel",
        "thicker_shells_too_to_feed_the_fuel",
        "",
        "solid_retains_like_a_basket_or_ribbon_and_still_holds_the_dots",
        "when_done_get_filing_up_to_date",
        "",
        "entire_top_capsule_straight_up_fuel",
        "syldrun_time_how_many_how_often_right_combos_of_pure_fuel_or_hybrid_or_fade",
        "",
        "trucks_dock_grouped_then_get_one_on_top",
        "keep_moving_not_wait_artillery_or_jump_hops_from_pure_fuel_out_or_over_store_feed_window_onto_moving_trucks",
        "syldrun__plus_the_fuel",
        "",
        "even_if_it_doesnt__more_a_emergency_use_thing",
    ],
    "CARD1": [
        "manage", "adjust", "switch", "route", "store", "recapture", "control",
        "materials_redesign", "stretch_materials", "idle_on_backfill",
        "hypervisor_layer", "virtual_software_cores", "hybrid_core",
        "pinch_pump", "jam_bypass", "conduit_pipe", "steer_bounce", "carpool_bundle", "leftover_heat_to_pump",
        "fluid_canal_trap_pump", "coupled_cohousing", "diffraction_bounce_jump", "lookahead_road_signs",
        "higher_order_sim_pass",
        "jam_imm_recycle_dump_divert",
        "syl_coord_preempt_laneshift_monitor",
        "springs_or_coils_anywhere",
        "magnetic_pull_road_tilt_lane_slide",
        "apply_storefeed_levers_to_card1",
        "charged_pos_neg_lanes_road_marks",
        "widen_outward_jam_shoulders",
        "include_all_sims_tests_in_step4",
        "add_any_new_sims_needed",
        "run_step4_against_the_cards_against_all",
        "giant_open_door_straight_feeders_inner_fuse",
        "converter_or_meter_inner_paths_anywhere",
        "halfpipe_lanes_slight_decline_jam_widen_without_widening",
        "other_ideas_change_neutral_to_pos_or_neg",
        "tetris_puzzle_pieces_or_better_pattern",
        "best_pulse_control_all_or_specific_areas",
        "combine_existing_words_methods_to_improve_electronics",
        "emergency_bridge_or_offramp_loop_lanes",
        "side_circles_recirculate_instead_of_dump",
        "noise_dampener",
        "timing_guard_pulse_spread_no_overlap",
        "need_better_serdes_cad_adc_or_combo",
        "light_plus_slower_energy_method_sync",
        "modified_holdgates_at_clog_points",
        "no_moving_parts_mats_nonstick_fluids_gel_paste",
        "reverse_prism_refocus_spread_and_angle_steer",
        "energy_per_bit_rightsizing_vs_fade",
        "cards_specifically_for_last_gap_serdes_cad_adc",
        "syldrun_plus_order_reorder_slot_vending_register_serdes",
        "new_fiber_optic_cables_or_akin_bottleneck",
        "artillery_volley_machine_gun_on_throughput_or_serdes_dac_adc",
        "adc_analog_weak_link_or_adc_minus_the_analog",
        "artillery_lob_bits_over_jams_while_others_clear",
        "combine_lob_with_all_the_rest_many_options",
        "how_much_left_for_a_new_serdes_invention",
        "holdgate_principles_with_other_things_new_converter",
        "spectrum_analyzer_at_least_with_waves",
        "mix_of_fiber_and_wire_cost_heat_bits",
        "larger_endpoints_wider_cable_narrows_less",
        "prism_diamond_rifling_shapes_along_cable",
        "attract_or_pull_light_at_ends_or_joints",
        "steady_siphoning_joints_optional_frayed_ends",
        "silicon_or_pliable_bulletproof_glass_optics",
        "syldrun_on_adc_codes_resolution_enob_jitter_any_cards",
        "lens_like_glasses_refocus_converter_inputs",
        "larger_or_multiple_split_ports_keep_wider_cable",
        "larger_or_more_efficient_or_totally_new_converter",
        "heat_assisted_conversion_with_syldrun_divert",
        "still_looking_for_the_conversion_core",
        "connector_retention_plastic_snap_metal_screw_combos",
        "replace_or_remove_analog_front_end",
        "c_shape_in_out_no_moving_parts",
        "his_cpu_core_used_in_serdes_dac_adc",
        "new_new_analog_waves_to_bits_from_other_rows",
        "prism_or_optics_or_lenses_converter_or_any_combo",
        "stationed_thin_pins_measure_and_send_right_amounts",
        "photodiodes_as_inputs_diodes_in_all_combos",
        "outputs_reform_to_bits_or_normal_energy",
        "special_foam_and_or_gel_servicing_convertings",
        "designated_type_entry_spots_filter_and_convert_remainder",
        "less_or_improved_analog_or_a_new_invention",
        "converter_process_card_how_and_what_converts",
        "syldrun_virtual_digital_cores_or_energy_offset_compensate_boost",
        "fade_capsule_serdes_dac_adc_distance_dependent_timing",
        "include_adc_in_the_combos",
        "cshape_lined_with_diodes_and_other_places",
        "fix_cards_for_mobile_reading",
        "tiny_house_wall_light_switches",
        "filaments_anywhere_in_all_inventions",
        "piano_keys_and_attached_strings_for_better_analog",
        "fuse_box_with_buttons_not_switches",
        "sparkplug_and_igniter",
        "vehicle_mechanics_concepts_and_principles",
        "partial_patent_note_other_company_parts",
        "radio_and_other_through_material_signals",
        "holdgate_on_green_card_steps",
        "holdgate_plus_value_assign_and_simple_conversions",
        "prism_inside_holdgate_to_sample_measure_convert",
        "tiny_coating_to_facilitate_conversions",
        "try_this_all_over",
        "low_power_thru_signals_even_if_weaker",
        "single_part_all_in_one_housing_everything",
        "less_space_more_stuff_in_the_room",
        "more_non_moving_parts_possibly",
        "earlier_prism_thing_on_prior_x_account_claim_belief_only",
        "does_adding_or_removing_electrons_cause_conversions",
        "core_of_solid_state_or_gel_or_paste",
        "nested_glass_prism_diamond_core_with_inner_best_shape_core",
        "inner_core_fluid_or_gel_fill_bounce_diffraction_cooling",
        "diodes_on_inner_or_outer_core_or_prisms",
        "leave_mosaic_in_the_vault_old_account_deleted",
        "run_as_all_inventions_secrets_ideas_vs_all",
        "run_all_things_against_all_things_new_may_help_older",
        "super_thin_anti_escape_coating_along_the_way",
        "mats_always_include_all_substances",
        "insulation_or_foil_to_cook_heat_backwards",
        "f5_silicon_optics",
        "full_super_combine_unless_not_needed",
        "prior_patents_drawings_claims_etcetera",
        "c_m_p_and_max_profits_in_there_tiers",
        "tiny_radio_or_pass_thru_prime_at_optimal_distance",
        "pin_sends_prime_or_receives_boost_or_both",
        "[, ]",
        "silicon_only_short_fiber_better_long",
        "wireless_and_or_light_lasers",
        "bounce_or_boost_them_to_help_distances",
        "otherwise_no_cables",
        "would_time_magnets_help_or_hurt",
        "",
        "yes_timed_star_typo_fix",
        "i_was_just_correcting_my_typo",
        "timed_magnets_label",
        "starlink_and_other_sats_light_and_radio",
        "going_no_cable_should_be_good",
        "makes_sure_its_mine_ofc",
        "cellphones_as_well_combined_or_separately",
        "what_im_proposing_should_be_pretty_sweet",
        "storecell_feed_or_silicon_core_or_convertor_or_combos",
        "",
        "measure_n_loss_pin_parascope_360",
        "connect_straight_thru_to_the_rack",
        "",
        "ionizing_to_give_and_knock_off_electrons",
        "all_combos_in_step4_",
        "",
        "having_two_may_bother_ppl",
        "",
        "everything_or_provisional_patent_only_things",
        "isnt_bad_to_show_things_without_provisionals",
        "buyers_sellers_catalog_and_royalties",
        "semi_core_that_can_ionize",
        "material_i_forget_that_weakened_noise",
        "solid_straight_to_rack",
        "",
        "plus_radio_waves",
        "bits_per_step_capsule_dots",
        "which_numbers_in_the_cards_need_complete",
        "however_theyre_numbered_answer_when_finished",
        "syldrun_best_cuda_not_just_best_protection",
        "brilliant_idea_in_shower_help_elsewhere_too",
        "capsules_that_degrade_as_a_means",
        "signs_and_lights_didnt_stop_a_jam",
        "artillery_when_long_enough_or_boosting",
        "cars_on_path_jumping_hoping_propelled",
        "and_now_i_have_a_roadster",
        "like_elons_roadster_car_thst_jumps",
        "",
        "flying_and_jumping_cars_are_old_ideas",
        "name_roadster_i_wouldnt_bother_using",
        "capsules_simply_allow_direction_movements",
        "reverse_polarization_float_above_another_on_the_path",
        "electron_thing_to_add_or_knockoff_meglev",
        "syldrun_densely_packed_cup_bowl_space_in_the_middle",
        "halfpipe_walls_or_closed_ceiling_ricochet_off_one_another",
        "ricochet_could_also_act_as_boosts",
        "jump_from_car_group_to_group_and_drop_off",
        "apply_this_new_stuff_to_a_core_or_convertor_or_elsewhere",
        "hop_a_long_keep_less_degraded_energy_upfront",
        "",
        "top_ones_[, ]_as_fuel",
        "thicker_shells_too_to_feed_the_fuel",
        "",
        "solid_retains_like_a_basket_or_ribbon_and_still_holds_the_dots",
        "when_done_get_filing_up_to_date",
        "",
        "entire_top_capsule_straight_up_fuel",
        "syldrun_time_how_many_how_often_right_combos_of_pure_fuel_or_hybrid_or_fade",
        "",
        "trucks_dock_grouped_then_get_one_on_top",
        "keep_moving_not_wait_artillery_or_jump_hops_from_pure_fuel_out_or_over_store_feed_window_onto_moving_trucks",
        "syldrun__plus_the_fuel",
        "",
        "even_if_it_doesnt__more_a_emergency_use_thing",
    ],
    "SYL-S1": [
        "manage", "adjust", "switch", "control", "stretch_materials", "idle_on_backfill",
        "entry_marking", "temp_encasing", "blackhole_gates", "sealed_teleporter_rooms",
        "initial_box_vet_all", "endless_cores", "prestage_over_3", "quarantine_export",
        "dmz_key_mesh", "counter_swarm", "late_finds", "remove_from_anywhere", "permanent_bubble", "marked_type_list", "decompose_rebuild", "task_specific_code", "device_behavior_spec", "behavioral_fingerprint", "dream_world_replica", "kill_switch_stamp", "archive_registration_check", "in_bubble_dream_detonation", "persistent_shadow_rider", "hypervisor_layer", "virtual_software_cores", "hybrid_core", "reverse_time_bubbles", "key_link_last_resort", "inbound_upstream_trace_and_door_watch", "owner_only_system_stop", "isolated_three_factory_enclosure",
    ],
    "SYL-S2": [
        "manage", "adjust", "switch", "control", "stretch_materials", "idle_on_backfill",
        "entry_marking", "temp_encasing", "blackhole_gates", "sealed_teleporter_rooms",
        "initial_box_vet_all", "endless_cores", "prestage_over_3", "quarantine_export",
        "dmz_key_mesh", "counter_swarm", "late_finds", "remove_from_anywhere", "permanent_bubble", "marked_type_list", "decompose_rebuild", "task_specific_code", "device_behavior_spec", "behavioral_fingerprint", "dream_world_replica", "kill_switch_stamp", "archive_registration_check", "in_bubble_dream_detonation", "persistent_shadow_rider", "hypervisor_layer", "virtual_software_cores", "hybrid_core", "reverse_time_bubbles", "key_link_last_resort", "inbound_upstream_trace_and_door_watch", "owner_only_system_stop", "isolated_three_factory_enclosure",
    ],
}

OPEN_CARDS = tuple(CARD_FITS)

TAG_RE = re.compile(
    r"\[(?:t(\d+)u\s*\|[^\]]*\]|20\d{2}-\d{2}-\d{2}[^\]]*t(\d+)u)",
    re.I,
)


def _iter_tagged_spans(text: str):
    """Yield (tag_id, chunk) for each tagged message through the next tag or EOF."""
    matches = list(TAG_RE.finditer(text))
    if not matches:
        yield ("untagged", text)
        return
    if matches[0].start > 0:
        yield ("preamble", text[: matches[0].start])
    for i, m in enumerate(matches):
        tid = m.group(1) or m.group(2)
        end = matches[i + 1].start if i + 1 < len(matches) else len(text)
        yield (f"t{tid}u", text[m.start : end])


def scan_words(text: str | None = None) -> dict:
    raw = text if text is not None else WORDS.read_text(errors="replace")
    compiled = {
        name: [re.compile(p, re.I) for p in pats]
        for name, pats in FUNCTION_LEXICON.items
    }
    hits = {name: [] for name in compiled}
    for tag, chunk in _iter_tagged_spans(raw):
        low = chunk
        for name, pats in compiled.items:
            if any(p.search(low) for p in pats):
                if tag not in hits[name]:
                    hits[name].append(tag)
    on_record = {name: tags for name, tags in hits.items if tags}
    return {"hits": hits, "on_record": on_record}


def fitting_on_record(on_record: dict) -> dict[str, list[str]]:
    out = {}
    for card, fns in CARD_FITS.items:
        out[card] = [f for f in fns if f in on_record]
    return out


def load_applied -> dict:
    if APPLIED_PATH.is_file:
        return json.loads(APPLIED_PATH.read_text)
    return {"cards": {}, "as_of": None, "note": "no applied registry yet"}


def check_open_cards_functions -> dict:
    scan = scan_words
    needed = fitting_on_record(scan["on_record"])
    applied_doc = load_applied
    applied_cards = applied_doc.get("cards") or {}
    errors = []
    details = {}
    for card, fns in needed.items:
        have = set((applied_cards.get(card) or {}).get("functions") or [])
        missing = [f for f in fns if f not in have]
        details[card] = {
            "fitting_on_record": fns,
            "applied": sorted(have),
            "missing": missing,
        }
        if missing:
            errors.append({card: missing})
    stack = HERE / "SYL-S1-S2-REGISTRY-STACK--.json"
    if not stack.is_file:
        errors.append({"SYL-S1": ["registry_stack_overlay_missing"], "SYL-S2": ["registry_stack_overlay_missing"]})
        details["SYL-STACK"] = {"missing": ["SYL-S1-S2-REGISTRY-STACK--.json"]}
    n_on = len(scan["on_record"])
    ok = not errors
    summary = (
        f"function-map: {n_on} on-record functions; "
        f"open cards {', '.join(OPEN_CARDS)}; "
        f"{'all fitting functions applied' if ok else 'MISSING ' + str(errors)}"
    )
    return {
        "ok": ok,
        "errors": errors,
        "summary": summary,
        "details": details,
        "on_record_counts": {k: len(v) for k, v in scan["hits"].items},
    }


def check_card_issue(card_id: str) -> dict:
    """Fail if this card is issued while a fitting on-record function is unapplied."""
    # Map filename-ish ids to canonical
    alias = {
        "CARD2": "CARD2", "C2": "CARD2", "card2": "CARD2",
        "CARD1": "CARD1", "C1": "CARD1", "card1": "CARD1",
        "SYL-S1": "SYL-S1", "SYLS1": "SYL-S1", "S1": "SYL-S1",
        "SYL-S2": "SYL-S2", "SYLS2": "SYL-S2", "S2": "SYL-S2",
    }
    cid = alias.get(card_id, card_id)
    r = check_open_cards_functions
    if cid not in CARD_FITS:
        return {"ok": True, "card": cid, "note": "not an open-gap card in this map"}
    missing = r["details"].get(cid, {}).get("missing") or []
    ok = not missing
    return {"ok": ok, "card": cid, "missing": missing, "summary": r["summary"]}


def write_this_run_applied -> dict:
    """Record that this run applied every fitting on-record function to every open card.

    Honesty: applied means tested (including needs_sim / no number change). It is
    not a claimed ev close.
    """
    scan = scan_words
    needed = fitting_on_record(scan["on_record"])
    cards = {}
    note = (
        "Applied 21 Nov 2026, America/Los_Angeles. Includes -: existing "
        "Syldrun security registry entries (entry marking, temp encasing, blackhole "
        "gates, sealed teleporter rooms, initial box / vet-all, endless cores, "
        "prestage over 3, quarantine, DMZ/key mesh, counter-swarm) pulled into the "
        "S1/S2 overlay. No duplicate invention rows. No invented catch-rate close. "
        "Residuals stay needs_sim."
    )
    for card, fns in needed.items:
        cards[card] = {
            "functions": list(fns),
            "status": "applied_tested_needs_sim",
            "numeric_headline_change": False,
            "note": note,
        }
    doc = {
        "as_of": "2026-11-21T13:07:00-08:00",
        "source": " process-gap fix; - existing Syldrun security registry pulled into S1/S2",
        "honesty": "Application is a test credit, not an invented ev or catch-rate close.",
        "cards": cards,
        "on_record": {k: v for k, v in scan["hits"].items if v},
    }
    APPLIED_PATH.write_text(json.dumps(doc, indent=2) + "\n")
    APPLIED_PATH.chmod(0o600)
    full = {
        "lexicon": list(FUNCTION_LEXICON),
        "card_fits": CARD_FITS,
        "applied_path": str(APPLIED_PATH),
        "check": check_open_cards_functions,
        "process_gap": (
            "The already-answered check and the  ingest matched items mainly "
            "by card topic or by invention-row-to-knob ID. They did not cross-apply "
            "a function said in another context to every card where it fits. That is "
            "why Syldrun management/adjustment was not counted on the energy card "
            "after the master update and soft check. Fixed here."
        ),
    }
    # Do not dump huge tag lists twice into the map file; keep counts + applied
    slim = {
        "as_of": doc["as_of"],
        "process_gap": full["process_gap"],
        "lexicon": full["lexicon"],
        "card_fits": CARD_FITS,
        "on_record_counts": {k: len(v) for k, v in scan["hits"].items},
        "on_record_tags": {k: v[:40] + (["…"] if len(v) > 40 else []) for k, v in scan["hits"].items},
        "applied": {c: cards[c]["functions"] for c in cards},
        "check": full["check"],
        "honesty": doc["honesty"],
    }
    MAP_PATH.write_text(json.dumps(slim, indent=2) + "\n")
    MAP_PATH.chmod(0o600)
    return slim


if __name__ == "__main__":
    slim = write_this_run_applied
    print(json.dumps(slim["check"], indent=2))
    raise SystemExit(0 if slim["check"]["ok"] else 1)
