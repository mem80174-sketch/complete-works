"""PUBLIC state legal limits for a single self-propelled vehicle (no permit), read Nov 27 2026 for .
Fields: su_len_ft (single-unit length; None = no stated single-vehicle limit found), height_ft, pop_2020_M (US Census 2020, rounded), src.
src codes: G = growtrucking.com state-by-state read of each statute (checked Oct 16-21 2026);
W = WASHTO Guide (2009) Appendix A/B; C = Caltrans CVC 35400 page; MI = MCL 257.719 / MDOT T-1;
MN = MN DPS page; CO = CDOT length sheet; U = secondary/unverified (verify before relying).
Federal (PUBLIC, 23 CFR 658): width 102 in on the National Network; 80,000 lb GVW, 20,000 lb single axle, 34,000 lb tandem on Interstates;
bridge formula W = 500*(L*N/(N-1) + 12*N + 36). Buses up to 45 ft are protected on the Interstate/NN; many states also allow 45 ft motor homes.
Not legal advice; counsel/permit office confirms before any build."""
STATES={
'AL':(40,13.5,5.02,'G'),'AK':(45,15.0,0.73,'G'),'AZ':(40,13.5,7.15,'G'),'AR':(40,14.0,3.01,'G'),'CA':(40,14.0,39.54,'C/G'),
'CO':(45,14.5,5.77,'CO/G'),'CT':(45,13.5,3.61,'G'),'DE':(40,13.5,0.99,'G'),'FL':(40,13.5,21.54,'U (mod24) F.S. 316.515'),'GA':(None,13.5,10.71,'G (no single-vehicle limit found; verify)'),
'HI':(45,14.0,1.46,'G'),'ID':(45,14.0,1.84,'W'),'IL':(42,13.5,12.81,'G'),'IN':(40,13.5,6.79,'G'),'IA':(45,13.5,3.19,'G'),
'KS':(45,14.0,2.94,'U (K.S.A. 8-1904 summary)'),'KY':(45,13.5,4.51,'G'),'LA':(45,13.5,4.66,'G'),'ME':(45,13.5,1.36,'G'),'MD':(40,13.5,6.18,'G'),
'MA':(40,13.5,7.03,'G'),'MI':(40,13.5,10.08,'MI'),'MN':(45,13.5,5.71,'MN'),'MS':(40,13.5,2.96,'G'),'MO':(45,14.0,6.15,'G (14 ft Interstate/designated)'),
'MT':(55,14.0,1.08,'G'),'NE':(45,14.5,1.96,'G (WASHTO 2009 said 40)'),'NV':(40,14.0,3.10,'G'),'NH':(45,13.5,1.38,'G'),'NJ':(40,13.5,9.29,'G'),
'NM':(40,14.0,2.12,'G'),'NY':(40,13.5,20.20,'U (mod24)'),'NC':(40,14.0,10.44,'G'),'ND':(50,14.0,0.78,'G'),'OH':(40,13.5,11.80,'U (R.C. 5577.05 summary)'),
'OK':(45,13.5,3.96,'G (13.5 county roads)'),'OR':(40,14.0,4.24,'G'),'PA':(40,13.5,13.00,'G'),'RI':(40,13.5,1.10,'G'),'SC':(40,13.5,5.12,'G'),
'SD':(45,14.0,0.89,'G'),'TN':(45,13.5,6.91,'G'),'TX':(45,14.0,29.15,'W/mod24'),'UT':(45,14.0,3.27,'W'),'VT':(46,13.5,0.64,'G'),
'VA':(40,13.5,8.63,'G'),'WA':(40,14.0,7.71,'G'),'WV':(40,13.5,1.79,'G'),'WI':(45,13.5,5.89,'G'),'WY':(60,14.0,0.58,'G'),
}
assert len(STATES)==50
FED={'width_in':102,'gvw_lb':80000,'single_axle_lb':20000,'tandem_lb':34000,'semitrailer_min_ft':48,'twin_ft':28,'bus_ft':45}
def bridge_lb(L_ft,N): return 500*(L_ft*N/(N-1)+12*N+36)
def legal_states(L_ft,H_ft=None,ga_ok=True):
    out=[]
    for s,(su,h,p,src) in STATES.items():
        okL = (su is None and ga_ok) or (su is not None and L_ft<=su)
        okH = H_ft is None or H_ft<=h
        if okL and okH: out.append(s)
    return out
def pop_share(states): 
    tot=sum(v[2] for v in STATES.values()); return sum(STATES[s][2] for s in states)/tot
