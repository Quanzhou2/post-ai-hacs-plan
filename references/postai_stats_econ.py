"""Statistical & economic extensions for the post-AI-era plan.
Pure standard library; seed fixed for reproducibility."""
import math, random, statistics as st
random.seed(42)

def pct(xs, q):
    xs = sorted(xs); k = (len(xs)-1)*q; f = math.floor(k); c = min(f+1, len(xs)-1)
    return xs[f] + (xs[c]-xs[f])*(k-f)

def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0]*len(xs)
    for rank, i in enumerate(order): r[i] = rank
    return r

def spearman(x, y):
    rx, ry = ranks(x), ranks(y); mx, my = st.mean(rx), st.mean(ry)
    num = sum((a-mx)*(b-my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))
    return num/den

def gini(xs):
    xs = sorted(max(0.0, x) for x in xs); n = len(xs); s = sum(xs)
    return (2*sum((i+1)*x for i, x in enumerate(xs))/(n*s)) - (n+1)/n

print("=== A. CES production: labor share vs AI efficiency A and elasticity of substitution sigma ===")
alpha = 0.55
for sigma in [0.5, 1.0, 1.5, 3.0]:
    row = []
    for A in [1, 10, 100]:
        if sigma == 1.0:
            sL = alpha
        else:
            rho = (sigma-1)/sigma
            sL = alpha / (alpha + (1-alpha)*A**rho)
        row.append(f"A={A:>3}: sL={sL:.3f}")
    print(f"sigma={sigma}: " + " | ".join(row))

print("\n=== B. Baumol two-sector: employment share of human-presence sector ===")
gA1, gA2 = 0.08, 0.005   # productivity growth: AI-intensive vs human-presence sector
for eps in [0.5, 0.8, 1.5]:
    out = []
    for t in [0, 10, 20, 30]:
        p1, p2 = math.exp(-gA1*t), math.exp(-gA2*t)
        s2 = p2**(1-eps) / (p1**(1-eps) + p2**(1-eps))
        out.append(f"t={t:>2}: {s2*100:5.1f}%")
    print(f"consumption elasticity eps={eps}: " + " | ".join(out))

print("\n=== C. Optimal top/rent tax (Saez: tau* = 1/(1+a*e)) and Laffer peak 1/(1+e) ===")
for a in [1.5, 2.0]:
    for e in [0.0, 0.25, 0.5]:
        tau = 1/(1+a*e)
        print(f"Pareto a={a}, elasticity e={e:.2f}: tau*={tau*100:5.1f}%  (Laffer peak on the base {100/(1+e):.0f}%)")
for tau in [0.3, 0.5, 0.7]:
    e = 0.25
    dwl = 0.5*e*tau**2/(1-tau)
    rev = tau*(1-tau)**e
    print(f"tau={tau:.1f}, e=0.25: revenue index {rev:.3f}, Harberger DWL {dwl*100:4.1f}% of base, DWL/revenue {dwl/rev*100:4.1f}%")

print("\n=== D. Monte Carlo uncertainty propagation (100,000 draws) ===")
M = 100_000
dS, taus, Ys, D, U, gap = [], [], [], [], [], []
deltas, rs, cws, cks = [], [], [], []
for _ in range(M):
    ds = random.triangular(0.02, 0.30, 0.10)
    tau = random.uniform(0.40, 0.60)
    g = random.uniform(0.02, 0.06)          # real GDP growth over 10 yrs
    Y10 = 140e12*(1+g)**10
    N10 = 1.38e9
    d = random.triangular(0.01, 0.08, 0.04)
    r = random.triangular(0.10, 0.50, 0.30)
    cw = random.uniform(0.70, 0.90); ck = random.uniform(0.20, 0.40)
    dS.append(ds); taus.append(tau); Ys.append(g); deltas.append(d); rs.append(r); cws.append(cw); cks.append(ck)
    D.append(tau*ds*Y10/N10); U.append(d/(d+r)); gap.append((cw-ck)*ds*(1-tau*(0.8-ck)/(cw-ck)))
for name, xs, fmt in [("China dividend in 10y (RMB/person/yr, 2025 prices)", D, "{:,.0f}"),
                      ("Steady-state structural unemployment U*", [u*100 for u in U], "{:.1f}%"),
                      ("Residual demand gap after dividend (% GDP)", [x*100 for x in gap], "{:.2f}%")]:
    print(f"{name}: median {fmt.format(pct(xs,.5))}, 90% interval [{fmt.format(pct(xs,.05))}, {fmt.format(pct(xs,.95))}]")
print("P(dividend >= 9,000 RMB floor) =", f"{sum(1 for x in D if x>=9000)/M*100:.1f}%")
print("P(U* > 10%) =", f"{sum(1 for u in U if u>0.10)/M*100:.1f}%")
print("Global sensitivity (Spearman rank corr.):")
print(f"  dividend vs dS_K {spearman(dS[:20000],D[:20000]):+.2f}, tau {spearman(taus[:20000],D[:20000]):+.2f}, growth {spearman(Ys[:20000],D[:20000]):+.2f}")
print(f"  U* vs delta {spearman(deltas[:20000],U[:20000]):+.2f}, r {spearman(rs[:20000],U[:20000]):+.2f}")

print("\n=== E. Distribution: Gini & poverty, synthetic population (n=100,000) ===")
n = 100_000
lab = [random.lognormvariate(0, 0.6) for _ in range(n)]
cap_w = [random.paretovariate(1.5) for _ in range(n)]   # ownership weights, heavy tail
sl, sw = sum(lab), sum(cap_w)
def incomes(labor_share, unemp, div_share):
    Ytot = n * 1.0
    emp = [0.0 if random.random() < unemp else x for x in lab]
    se = sum(emp)
    L = [x/se*labor_share*Ytot for x in emp]
    capital_total = (1-labor_share-div_share)*Ytot
    K = [w/sw*capital_total for w in cap_w]
    dv = div_share*Ytot/n
    return [l+k+dv for l, k in zip(L, K)]
base = incomes(0.55, 0.05, 0.0)
pov_line = 0.5*pct(base, .5)
for label, inc in [("Pre-AI (sL=0.55, U=5%)", base),
                   ("Post-AI, no dividend (sL=0.35, U=15%)", incomes(0.35, 0.15, 0.0)),
                   ("Post-AI + dividend tau=0.5 (10% GDP)", incomes(0.35, 0.15, 0.10)),
                   ("Post-AI + dividend tau=0.7 (14% GDP)", incomes(0.35, 0.15, 0.14))]:
    top1 = sum(sorted(inc)[-n//100:])/sum(inc)
    pov = sum(1 for x in inc if x < pov_line)/n
    print(f"{label:42s} Gini {gini(inc):.3f} | top-1% share {top1*100:4.1f}% | poverty (<50% pre-AI median) {pov*100:4.1f}%")

print("\n=== F. Trigger reliability: CUSUM on quarterly capital-share deviations (noise sd 0.8pp) ===")
def run_length(shift_per_q, k, h, sd=0.8, maxq=400):
    S, t = 0.0, 0
    while t < maxq:
        t += 1
        x = random.gauss(shift_per_q*t, sd)  # deviation from baseline (pp)
        S = max(0.0, S + x - k)
        if S > h: return t
    return maxq
for k, h in [(0.4, 3.2), (0.4, 4.0)]:
    arl0 = st.mean(run_length(0.0, k, h) for _ in range(3000))
    arl1 = st.mean(run_length(0.25, k, h) for _ in range(3000))  # ramp 1pp/yr
    print(f"k={k}pp h={h}pp: false-alarm ARL0 ~{arl0:5.0f} quarters ({arl0/4:4.0f} yr); detection of 1pp/yr ramp after ~{arl1:4.1f} quarters")

print("\n=== G. Bayesian test of Feng Ji's hypothesis via new-task employment growth ===")
# H_F: new-task employment share grows 0.0pp/yr; H_H (historical): 0.5pp/yr; annual measurement sd 0.4pp
def posterior_path(true_mu, prior=0.5, years=8, sd=0.4):
    p = prior; path = []
    for _ in range(years):
        x = random.gauss(true_mu, sd)
        lF = math.exp(-0.5*((x-0.0)/sd)**2); lH = math.exp(-0.5*((x-0.5)/sd)**2)
        p = p*lF/(p*lF + (1-p)*lH); path.append(p)
    return path
for label, mu in [("World where Feng Ji is right", 0.0), ("World where history repeats", 0.5)]:
    paths = [posterior_path(mu) for _ in range(5000)]
    meds = [st.median(pp[y] for pp in paths) for y in range(8)]
    print(f"{label:30s} median P(H_F | data) by year 1..8: " + " ".join(f"{m:.2f}" for m in meds))

print("\n=== H. Pilot design: clustering and multiple outcomes ===")
n_ind = 2*(1.96+0.8416)**2*0.21/0.02**2
for m, icc in [(50, 0.02), (50, 0.05), (200, 0.05)]:
    de = 1+(m-1)*icc
    print(f"cluster size {m}, ICC {icc}: design effect {de:.2f} -> {n_ind*de:,.0f} per arm ({math.ceil(n_ind*de/m)} clusters)")
z_bonf = 2.734  # two-sided alpha 0.05/8 KPIs
print(f"Bonferroni for 8 primary KPIs inflates n by {((z_bonf+0.8416)/(1.96+0.8416))**2:.2f}x")

print("\n=== I. Housing capitalization of the dividend: share lost to rents = h*eta/(eps_s+eps_d) ===")
h, eta, eps_d = 0.30, 0.7, 0.7
for eps_s in [0.2, 0.5, 1.5, 3.0]:
    print(f"housing supply elasticity {eps_s}: {h*eta/(eps_s+eps_d)*100:4.1f}% of dividend captured by landlords")

print("\n=== J. Jevons paradox: why cheaper intelligence 'feeds the parasite' ===")
for el in [0.7, 1.0, 1.5]:
    cost_drop = 10
    q = cost_drop**el
    print(f"price elasticity of compute demand {el}: 10x cheaper -> usage x{q:5.1f}, total spend/energy x{q/cost_drop:4.2f}")

print("\n=== K. Piketty: capital share alpha = r*beta, beta = s/g ===")
for s, g, r in [(0.12, 0.03, 0.05), (0.15, 0.02, 0.06), (0.20, 0.02, 0.06)]:
    beta = s/g
    print(f"s={s:.2f} g={g:.2f} r={r:.2f}: wealth/income beta={beta:.1f}, capital share alpha={min(r*beta,1)*100:.0f}%")
