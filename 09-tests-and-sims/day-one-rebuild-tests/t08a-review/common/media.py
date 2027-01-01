"""Shared evaluator for a medium that itself stores and computes.
Each candidate is described by published device data for the closest real system.
Throughput per litre is the smaller of the device-rate limit and the heat-removal limit."""
import json, math, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = json.load(open(os.path.join(HERE, 'inputs.json')))
C = IN['baseline_chip']; S = IN['baseline_system']
BASE_OPS_PER_J = C['fp8_dense_TFLOPS']*1e12/C['power_W']
BASE_J_PER_OP = 1/BASE_OPS_PER_J
SYS_L = S['dims_m'][0]*S['dims_m'][1]*S['dims_m'][2]*1000
BASE_OPS_PER_L = C['fp8_dense_TFLOPS']*1e12*S['gpus']/SYS_L
BASE_BITS_PER_L = C['hbm_GB']*8e9*S['gpus']/SYS_L
BASE_W_PER_L = S['power_W']/SYS_L
BASE_DEV_PER_MM2 = C['transistors']/C['die_mm2']

def wire_energy(area_um2, V=1.0, C_per_um=0.2e-15):
    """Energy to drive the local wiring of one device: wire length about twice the device pitch."""
    Lw=2*math.sqrt(area_um2)
    return 0.5*C_per_um*Lw*V*V

def evaluate(name, E_op, t_sw, area_um2, layer_um, bits_per_dev=1.0, retention_s=None,
             drive_eff=1.0, overhead=1.0, heat_W_per_L=BASE_W_PER_L, wall_per_W=1.0, source='', note='',
             switches=1.0, wire_V=None):
    """E_op: energy dissipated at the device per operation (J).
    drive_eff: share of wall energy that reaches the device.
    overhead: extra system energy factor (periphery, readout).
    wall_per_W: wall watts per watt dissipated at the device (cryo).
    layer_um: pitch of stacked layers in a 3D medium."""
    E_sw = E_op + (wire_energy(area_um2, wire_V) if wire_V else 0.0)
    E_op = E_sw*switches
    E_wall = E_op/drive_eff*overhead*wall_per_W
    ops_per_J = 1/E_wall
    dev_per_L = 1e15/(area_um2*layer_um)   # 1 L = 1e15 um^3
    rate_limit = dev_per_L/(t_sw*switches)
    E_dev_heat = E_op*overhead
    heat_limit = heat_W_per_L/E_dev_heat
    ops_L = min(rate_limit, heat_limit)
    bits_L = dev_per_L*bits_per_dev
    return dict(name=name, E_switch_J=E_sw, switches_per_op=switches, E_device_J=E_op, E_wall_J=E_wall, ops_per_J=ops_per_J,
                x_baseline_per_watt=ops_per_J/BASE_OPS_PER_J, switch_s=t_sw,
                devices_per_mm2=1e6/area_um2, x_baseline_area_density=(1e6/area_um2)/BASE_DEV_PER_MM2,
                devices_per_L=dev_per_L, ops_per_L=ops_L, x_baseline_per_L=ops_L/BASE_OPS_PER_L,
                limited_by='heat' if heat_limit < rate_limit else 'device rate',
                bits_per_L=bits_L, x_baseline_memory=bits_L/BASE_BITS_PER_L, retention_s=retention_s,
                break_even_E_device_J=BASE_J_PER_OP*drive_eff/(overhead*wall_per_W),
                break_even_switch_s=dev_per_L/BASE_OPS_PER_L,
                source=source, note=note)

def baseline():
    return dict(chip=C['name'], ops_per_J=BASE_OPS_PER_J, J_per_op=BASE_J_PER_OP, system_L=SYS_L,
                ops_per_L=BASE_OPS_PER_L, bits_per_L=BASE_BITS_PER_L, W_per_L=BASE_W_PER_L,
                transistors_per_mm2=BASE_DEV_PER_MM2)

def diode_cascade(Vdd=1.0, Vf=0.3, Rload=1e5, n=8):
    """Passive diode-resistor OR chain. Each stage loses a forward drop. Returns output level per stage."""
    out=[]; v=Vdd
    for i in range(n):
        v = max(0.0, v-Vf); out.append(v)
    return out

# Switches per 8-bit operation. An 8-bit array multiplier has about 64 partial products and
# roughly 50 to 60 full adders. Digital reading uses 100 switches per op (swept 10 to 1000).
# Analog in-memory reading uses 1 switch per op.
DIGITAL_SWITCHES = 100
