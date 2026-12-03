"""Quantitative backbone for the post-AI-era plan (Feng Ji's questions).
All inputs are approximate, round-number public figures; the model is parametric on purpose."""
import math

print("=== 1. Displacement vs reabsorption (steady-state structural unemployment) ===")
# dU/dt = delta*(1-U) - r*U  ->  U* = delta/(delta+r); half-life of adjustment ln2/(delta+r)
for label, delta, r in [("Historical (industrial/IT)", 0.01, 0.50),
                        ("AI fast, still some 'higher ground'", 0.04, 0.35),
                        ("AI fast, no higher ground", 0.06, 0.15),
                        ("AI fast + work-sharing/wage insurance", 0.06, 0.35)]:
    U = delta / (delta + r)
    print(f"{label:42s} delta={delta:.2f} r={r:.2f} -> U*={U*100:5.1f}%  adj. half-life={math.log(2)/(delta+r):.1f} yr")

print("\n=== 2. Demand gap when labor share falls (Ford-Reuther problem) ===")
mpc_w, mpc_k = 0.80, 0.30
for dshare in [0.05, 0.10, 0.20, 0.30]:
    gap = (mpc_w - mpc_k) * dshare
    mult = 1.5  # conservative empirical multiplier range 1.0-1.5 (partial offset by investment/exports/prices)
    print(f"labor share -{dshare*100:4.0f}pp -> direct consumption gap {gap*100:4.1f}% GDP, output gap if unoffset ~{gap*100:4.1f}-{gap*mult*100:4.1f}% GDP")

print("\n=== 3. Automatic Civilization Dividend: D = tau * dS_K * Y / N ===")
econ = {"China": dict(Y=140e12, N=1.405e9, cur="RMB", floor=9_000),   # ~urban dibao/yr
        "USA":   dict(Y=30.5e12, N=3.40e8,  cur="USD", floor=15_650)}  # 2025 HHS poverty guideline, 1 person
for name, e in econ.items():
    print(f"-- {name} (Y={e['Y']/1e12:.1f}T {e['cur']}, N={e['N']/1e6:.0f}M, reference floor {e['floor']:,}/yr)")
    for dS in [0.05, 0.10, 0.20, 0.30]:
        for tau in [0.3, 0.5]:
            D = tau * dS * e["Y"] / e["N"]
            print(f"   dS_K={dS*100:3.0f}pp tau={tau:.1f}: D={D:10,.0f} {e['cur']}/person/yr ({D/12:8,.0f}/mo) = {D/e['floor']*100:5.1f}% of floor")
    full = e["floor"] * e["N"] / e["Y"]
    print(f"   Full floor-level UBI would cost {full*100:.1f}% of GDP")

print("\n=== 4. Pure sovereign-fund route: capital needed F = d*N/w ===")
for name, e, d in [("China", econ["China"], 10_000), ("USA", econ["USA"], 8_000)]:
    for w in [0.03, 0.04]:
        F = d * e["N"] / w
        print(f"{name}: d={d:,} {e['cur']} at withdrawal {w*100:.0f}% -> F={F/1e12:6.1f}T = {F/e['Y']:.2f}x GDP")
# years to build a fund to 1x GDP contributing c% of GDP/yr at real return r, GDP growing g
for c in [0.02, 0.04, 0.06]:
    F, Y, t = 0.0, 1.0, 0
    while F < Y and t < 200:
        F = F * 1.04 + c * Y; Y *= 1.03; t += 1
    print(f"contribute {c*100:.0f}% GDP/yr, r=4%, g=3% -> fund reaches 1x GDP in {t} yr")

print("\n=== 5. Why an energy/compute levy cannot fund a dividend (rent sits in the value spread) ===")
TWh_2030 = 945  # IEA base case data-centre demand 2030
for levy in [0.02, 0.05, 0.10]:
    print(f"levy ${levy:.2f}/kWh on {TWh_2030} TWh -> ${TWh_2030*1e9*levy/1e9:,.0f}B/yr  (vs world GDP ~$110T -> {TWh_2030*1e9*levy/110e12*100:.3f}%)")
w_h, c_h = 50.0, 1.0
print(f"substitute 1 knowledge-work hour: human ${w_h}, AI ${c_h} -> surplus share {(w_h-c_h)/w_h*100:.0f}% ; input cost share {c_h/w_h*100:.0f}%")

print("\n=== 6. Work-sharing: hours that keep employment constant ===")
# h_t = h0 * exp(-(gA - gY) t)
for gA, gY in [(0.03, 0.02), (0.05, 0.02), (0.08, 0.03)]:
    t32 = math.log(40/32) / (gA - gY); t28 = math.log(40/28) / (gA - gY)
    print(f"productivity +{gA*100:.0f}%/yr, demand +{gY*100:.0f}%/yr -> 40h->32h in {t32:4.1f} yr, ->28h in {t28:4.1f} yr")

print("\n=== 7. Arms race: repeated-game condition for a sustainable 'brake' agreement ===")
T, R, P, S = 10, 7, 3, 0   # temptation, mutual restraint, mutual race, sucker
dcrit = (T - R) / (T - P)
print(f"grim-trigger cooperation sustainable iff discount factor >= {dcrit:.3f}")
for detect in [1.0, 0.7, 0.4]:
    # one-shot deviation, caught with prob p -> permanent punishment:
    # T - R <= delta*p*(R-P)/(1-delta)  ->  delta >= (T-R)/((T-R)+p*(R-P))
    need = (T - R) / ((T - R) + detect * (R - P))
    print(f"   verification detection prob {detect:.1f} -> need delta >= {need:.3f}")
# raising the cost of being caught (sanctions make P_dev lower for the defector) also helps:
for P_sanc in [3, 0]:
    need = (T - R) / ((T - R) + 0.4 * (R - P_sanc))
    print(f"   detect 0.4, defector's punishment payoff {P_sanc} -> need delta >= {need:.3f}")

print("\n=== 8. Content market: Zipf attention, flooding by AI titles ===")
def H(n, s=1.0):
    if s == 1.0 and n > 10_000:
        return math.log(n) + 0.5772156649 + 1/(2*n)
    return sum(1/k**s for k in range(1, n+1))
for N, s in [(10_000, 1.0), (1_000_000, 1.0), (1_000_000, 1.1)]:
    Hn = H(N, s)
    top100 = H(100, s) / Hn
    r1000 = (1/1000**s) / Hn
    print(f"N={N:>9,} s={s}: top-100 share {top100*100:5.1f}%, rank-1000 title share {r1000*1e4:6.3f} bp")

print("\n=== 9. Pilot RCT sample size (detect 2pp change in employment, base 70%) ===")
za, zb, p, d = 1.96, 0.8416, 0.70, 0.02
n = 2 * (za + zb)**2 * p * (1-p) / d**2
print(f"n per arm = {n:,.0f}")

print("\n=== 10. Decision theory: break-even probability for building institutions now ===")
cost_prep = 0.003   # 0.3% GDP/yr for ~5 years of institution-building
loss_unprep = 0.08  # avoidable GDP-equivalent loss/yr for ~5 years if severe scenario hits unprepared
print(f"build now if P(severe) > {cost_prep/loss_unprep*100:.1f}%")

print("\n=== 11. Global floor: 1% of world GDP ===")
WGDP, NW, Npoor = 110e12, 8.2e9, 0.8e9
print(f"universal: ${0.01*WGDP/NW:,.0f}/person/yr ; targeted to poorest 0.8B: ${0.01*WGDP/Npoor:,.0f}/person/yr vs $3/day line=${3*365:,}")
