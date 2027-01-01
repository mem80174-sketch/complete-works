# Engine model for later combinations

Use common/engine_model.py. Call calibrate once before anything else.

## Functions
- propellant(fuel, pc, eps, of, extra_J): chamber temperature, c*, exit velocity and bulk density. Fuels: methane, hydrogen, propane, ammonia, methanol, ethanol.
- isp(p, pa, eta): specific impulse at ambient pressure pa.
- optimize_engine(cfg, **kw): sizes cooling for a design and returns Isp, mass, heat load, pressure drop and length.
- engine(cfg, **kw): one fixed design without the search.
- booster_dv(isp_sl, isp_vac, n_eng, m_eng, ...): booster burnout speed.
- electric_feed(mdot, pc, t_burn, ...): pump power and battery, motor and pump mass.
- ground_unit(kind, ...): heater, burner or chp energy balance.

## Knobs
mode ("single", "burn", "feed"), shafts, shape, legs, tilt, pc, eps, F_sl, k_wall, h_mult, f_mult, gas_factor, Tlim, extra_mass, extra_J.

## Reference points
| Case | Isp vac | Mass | Wall heat | Length |
|---|---|---|---|---|
| Raptor 3 class baseline | 350.0 s | 1525 kg | 65 MW | 2.13 m |
| Two hex shafts | 349.8 s | 1539 kg | 75 MW | 2.13 m |
| Seven hex shafts | 349.4 s | 1563 kg | 100 MW | 2.13 m |
| Three-leg split | 348.6 s | 1528 kg | 87 MW | 1.40 m |
| Two hex shafts, 600 W/mK liner, enhanced channels | 352.1 s | 1514 kg | 88 MW | 2.13 m |

## Guidance
- Use two hex shafts as the default for the engine. More shafts add heat load and mass.
- The split version is the one to use where a shorter engine bay matters.
- Electric boosting of thrust is not useful at rocket scale.
- For the hybrid feed, two separate drives or a shared feed are the lightest options.
- For ground uses, the benefit comes from enhanced heat-transfer surfaces and is a few points of efficiency.
- The model is calibrated near 250 tf and 330 bar. Far from that, treat mass as approximate.
