"""Design numbers of the five rough models. All are our own choices [D], tuned by hand on 25 Dec 2026; none is copied from a game."""
PAR=dict(
 ban=dict(P=[1.27,.14,7,.45,.3,10,1.5],one_in=220),                         # pay scale, act chance, bonus: guests per +x1, act chance, how fast it falls, spins, pay scale
 shove=dict(P=[.42,.215,.75,14,7,.36,125],one_in=220),                      # pay scale, act chance, in bonus, most shoves, quiet spins, bonus pay scale, shoves for the top win
 topple=dict(P=[.036,.2,.35,.6,.024,1.62,.22,.40,.025,.55,6,.47],one_in=220), # pay scale, aim, wobbly share low, high, tray chance, curve, bonus: wobbly share, pay scale, tray, first push, already down, how much steadier the last ones are
 walls=dict(P=[2.7,.05,.02,8,.85,.1,0.,3],one_in=220),                      # pay scale, rubble, rubble per wall, bonus spins, pay scale, rubble, -, walls already gone
 between=dict(P=[.0465,.33,.33,5,.0255,.7,.4,85,.6],one_in=220))            # pay scale, she lands, he lands, bonus spins, pay scale, he lands, far reels, distance for the top win, chance of a spin back
