
p='021-heat-activated-split-cells/test_split.py'
s=open(p).read()
old='''    Q_loss = loss_kW*cyc
    Q_need = Q_loss - heat_dis + max(heat_chg_abs, 0.0) + min(heat_chg_abs, 0.0)
    Q_need_hot = max(Q_need, 0.0)'''
new='''    # Time-step the stack temperature over the cycle: discharge, charge, idle.
    # Surplus heat above the operating temperature leaves through the jacket unless a
    # heat store is fitted; the heat store is credited separately (hold test).
    V, _ = stack_geometry(E_kWh, wh_l, ins)
    C_kWh_K = V*1000*KG_L*800.0/3.6e6
    dt = 0.05
    T = T_cell
    Q_ext = 0.0
    t = 0.0
    P_dis_heat = heat_dis/t_dis
    P_chg_heat = -heat_chg_abs/t_chg   # negative if absorbed
    while t < cyc - 1e-9:
        if t < t_dis:
            gen = P_dis_heat
        elif t < t_dis + t_chg:
            gen = P_chg_heat
        else:
            gen = 0.0
        T = T + (gen - loss_kW)*dt/C_kWh_K
        if T < T_cell:
            Q_ext += (T_cell - T)*C_kWh_K
            T = T_cell
        elif T > T_cell and not heat_store_fitted:
            T = T_cell   # surplus rejected
        t += dt
    Q_loss = loss_kW*cyc
    Q_need_hot = Q_ext'''
assert old in s
s=s.replace(old,new)
s=s.replace('''                 keep_hot_when_idle=True):''','''                 keep_hot_when_idle=True, heat_store_fitted=False):''')
open(p,'w').write(s)
print("patched")
