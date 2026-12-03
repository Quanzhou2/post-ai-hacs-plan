# Answering Feng Ji's "Most Important Question of the Post-AI Era": a quantified, step-by-step plan, with statistical and economic foundations

> [!NOTE]
> **Source basis.** Feng Ji (冯骥, Game Science / *Black Myth: Wukong*) published the essay 《后AI时代最重要的问题》 on his WeChat account in late November 2026. I worked from press summaries (The Paper, 36Kr, Zaobao, Sina, and others), not the full original text. All figures are rounded public approximations. They feed a **parametric model**, not a forecast: the model shows *how much*, *how fast*, and *under which conditions*. Every number comes from [postai_model.py](../models/postai_model.py) (core model) and [postai_stats_econ.py](../models/postai_stats_econ.py) (statistics and economics extensions, Section 7, fixed random seed), so you can rerun them with your own inputs.

### Where statistics and economics are used

| Field | Concepts | Where |
|---|---|---|
| Macro and growth economics | Task-based automation (Acemoglu–Restrepo), CES production with elasticity of substitution σ, Baumol cost disease, marginal propensity to consume and the multiplier, Piketty's wealth-to-income ratio | Sections 2 and 7.1 |
| Public finance | Brown cash-flow tax, Saez optimal top-tax formula, Laffer curve, Harberger deadweight loss, tax incidence and capitalization into housing, Henry George land tax, destination-based taxation | Pillar 1, Section 7.2 |
| Labor economics | Flow model of unemployment, wage insurance and moral hazard / adverse selection, Kurzarbeit, Jahoda's latent functions | Sections 2.2, Pillars 2 and 4, Section 7.2 |
| Industrial organization and game theory | Rents at bottlenecks, HHI concentration index, repeated prisoner's dilemma with imperfect monitoring, Jevons paradox | Pillars 3 and 5, Section 7.2 |
| Institutional and welfare economics | Commons governance (Ostrom), Coase and transaction costs, principal–agent problems, Tinbergen rule, Lucas critique, Goodhart's law, Gini and poverty measures | Section 7.2–7.3 |
| Statistics and econometrics | Monte Carlo uncertainty propagation, global sensitivity analysis (Spearman), CUSUM change-point detection, Bayesian hypothesis testing, power analysis with clustering and multiple-testing correction, causal identification (DiD, event study, synthetic control, shift-share, RD), measurement error | Sections 4 and 7.3–7.4 |

---

## 1. Turning Feng Ji's claims into testable statements

| # | Feng Ji's claim | Formal statement | Indicator to measure |
|---|---|---|---|
| C1 | "There is no higher ground left to move to." In the past, people moved from muscle work to brain work. AI now attacks brain work itself. | The rate of new-task creation $\dot N \to 0$ while the rate of automation $\dot I$ is large (task model of Acemoglu–Restrepo) | Share of employment in job titles that did not exist 10 years ago |
| C2 | "The clock has sped up": AI improves in weeks, but people retrain over years | Displacement rate δ rises while the reabsorption rate r falls | Flows out of jobs due to automation, and how fast displaced workers are re-employed |
| C3 | Intelligence has separated from the human body and become a capital good, bought "by the kilowatt-hour" | Labor share $s_L$ falls and capital share $s_K$ rises | Labor share of GDP, plus AI-rent share |
| C4 | The "parasite" hypothesis: nobody dares to brake. Efficiency gains hijack society's reward circuits | A multi-player prisoner's dilemma plus lock-in through dependency | Compute concentration (HHI), whether critical systems still work without AI |
| C5 | "i-shaped" split: tools are equal, but distribution and compute are not. The middle tier disappears | Exponent of the Zipf curve rises while supply N explodes | Revenue share of mid-tier creators |
| C6 | Meritocracy loses its justification. Real freedom includes "freedom from having to prove you are useful" | Social status and income separate from production | Wellbeing and meaning measures among people without jobs |
| C7 | Everyone holds "founder's shares" in civilization, so a universal dividend is a **right, not charity** | AI's training base is a commons, so rent from it should be returned to the public | Fraction τ of AI rent that is returned to the public |

---

## 2. Core analysis: why the market will not fix this alone

### 2.1 Labor share in the task model
Suppose output is a Cobb-Douglas combination of tasks. Then every task gets an equal share of spending, and **labor's share equals the share of tasks humans still perform**. If AI automates a fraction $a$ of today's human tasks and no new tasks appear (C1):

$$s_L(t) = s_L(0)\,\bigl(1-a(t)\bigr)$$

With $s_L(0)\approx0.55$, automating $a=36\%$ of human tasks cuts labor share by **20 percentage points**. That is the central scenario used below.

### 2.2 Speed (C2): steady-state structural unemployment

$$\dot U = \delta(1-U) - rU \;\;\Rightarrow\;\; U^* = \frac{\delta}{\delta + r}$$

| Regime | δ (displacement/yr) | r (reabsorption/yr) | **U\*** |
|---|---|---|---|
| Historical (industrial and IT eras) | 1% | 50% | **2.0%** |
| AI, some higher ground remains | 4% | 35% | **10.3%** |
| AI, **no higher ground** (Feng Ji's case) | 6% | 15% | **28.6%** |
| Same δ, but r raised by policy (Pillar 2) | 6% | 35% | **14.6%** |

**Deduction:** retraining alone (raising r) cannot bring U\* back to historical levels when δ is high. Two more things are needed: (a) separating income from employment, and (b) spreading the remaining work across more people.

### 2.3 Macro necessity: the demand gap ("who will buy the cars?")
Workers spend about 80% of extra income (marginal propensity to consume $c_w\approx0.8$). Capital owners spend about 30% ($c_k\approx0.3$). Moving income from labor to capital therefore cuts consumption:

$$\frac{\Delta C}{Y} = (c_w - c_k)\,\Delta s_L$$

| Drop in labor share | Direct consumption gap | Output gap if nothing offsets it (multiplier 1.0–1.5) |
|---|---|---|
| 5 pp | 2.5% of GDP | 2.5–3.8% |
| 10 pp | 5.0% | 5.0–7.5% |
| **20 pp** | **10.0%** | **10–15%** |

**Deduction:** a dividend is not only an ethical choice. It is a **macro-stabilizer**: without it, an AI-abundant economy suffers from too little demand. Returning a fraction τ of the shifted income closes the gap fully when

$$\tau^* = \frac{c_w - c_k}{c_d - c_k},$$

where $c_d$ is how much dividend recipients spend. With $c_d \approx c_w$, $\tau^* \to 1$. In practice, $\tau \approx 0.5$ closes half the gap. Falling prices from AI and new investment have to cover the rest. This sets the **design target τ ≈ 0.4–0.6**.

---

## 3. The plan: six pillars

```mermaid
flowchart TD
    A["AI rent: shift of income from labor to capital"] --> P1["P1 Civilization Dividend<br/>automatic, rule-based"]
    A --> F["Rent-capture financing stack"]
    F --> P1
    B["Speed of displacement"] --> P2["P2 Transition buffer<br/>wage insurance, hours indexation"]
    C["Arms race and lock-in"] --> P3["P3 Anti-lock-in<br/>verification, human fallback"]
    D["End of meritocracy"] --> P4["P4 Dignity institutions<br/>contribution accounts"]
    E["i-shaped content market"] --> P5["P5 Creative-economy rules<br/>provenance, licensing, discovery"]
    G["Rents concentrated in a few countries"] --> P6["P6 Global floor"]
    P1 --> K["Trigger-based roadmap and KPI dashboard"]
    P2 --> K
    P3 --> K
    P4 --> K
    P5 --> K
    P6 --> K
```

### Pillar 1: an automatic Civilization Dividend (answers C3, C6, C7)

**Rule (written into law now, paying zero until the trigger fires):**

$$D_t = \tau \cdot \max\bigl(0,\; s_K(t) - s_K(\text{base})\bigr)\cdot \frac{Y_t}{N_t}$$

Key property: **the dividend grows in proportion to the problem.** If Feng Ji turns out to be wrong and new tasks keep appearing, $\Delta s_K \approx 0$ and the program costs almost nothing. If he is right, it scales up on its own, faster than any legislature could act. This is how the plan handles the speed problem (C2) on the fiscal side.

**Payout per person per year (China: Y ≈ 140T RMB, N ≈ 1.405B; US: Y ≈ 30.5T USD, N ≈ 340M):**

| Rise in capital share | τ | China, RMB/yr (per month) | vs urban minimum-living allowance (~9,000/yr) | US, USD/yr (per month) | vs poverty line (15,650) |
|---|---|---|---|---|---|
| 5 pp | 0.5 | 2,491 (208) | 28% | 2,243 (187) | 14% |
| 10 pp | 0.5 | 4,982 (415) | 55% | 4,485 (374) | 29% |
| **20 pp** | **0.5** | **9,964 (830)** | **111%** | **8,971 (748)** | **57%** |
| 30 pp | 0.5 | 14,947 (1,246) | 166% | 13,456 (1,121) | 86% |

A universal payment at the floor level would cost **9.0% of GDP in China** and **17.4% in the US**. In the 20 pp scenario with τ = 0.5, the dividend redistributes 10% of GDP. That **fully funds a floor in China and about 60% of one in the US**. The difference comes from US price levels and the poverty line being high relative to average income per person.

**Why τ ≈ 0.5 and not 0.9?** Two independent arguments arrive at the same range. The demand-gap condition in Section 2.3 gives τ\* ≈ 0.4–0.6. The Saez optimal-tax formula τ\* = 1/(1 + a·e), with a Pareto tail parameter a = 1.5–2 and a taxable-income elasticity e = 0.25–0.5, gives **50–73%**. Above about 0.7, the Harberger deadweight loss rises to roughly 40% of the revenue collected (Section 7.2). For pure economic rents the elasticity e → 0, and the optimal rate approaches 100% (Henry George's argument). This is why the rent-tax instrument below can carry a higher rate than general taxes.

#### Financing stack: where the AI rent actually sits
**Finding 1: taxing inputs fails.** A levy on data-centre electricity, even at 0.10 USD/kWh on the IEA's projected 945 TWh for 2030, raises only about **94B USD a year, or 0.09% of world GDP**. Substituting one hour of knowledge work (human 50 USD, AI about 1 USD) leaves **98% of the value as surplus** and only 2% as input cost. **The rent is in the value spread, not in the electricity.** Input levies are only useful as a brake (Pillar 3), not as a funding source.

**Finding 2: the rent collects at bottlenecks**: advanced chips and fabs, energy and siting, distribution platforms (Feng Ji's "distribution is not equalized"), and frontier model weights. So the plan taxes those points:

| Instrument | How it works | Why it does not distort investment | Precedent |
|---|---|---|---|
| **AI resource-rent tax** (cash-flow / Brown tax with full expensing) | A special tax on profit above the normal return | A cash-flow tax at rate t multiplies every project's NPV by (1−t), so the set of profitable investments does not change | Norway's petroleum regime: 22% corporate tax + 56% special tax = 78% marginal rate |
| **Public equity "founder's shares"** | Firms above a scale threshold issue about 1–2% new shares a year to a public fund, up to a 20–30% cap | Dilution, not a cash outflow. Public owners share both upside and downside | China's 2017 transfer of 10% of state-owned enterprise equity to social-security funds; the 2025 US government stake in Intel; the "Windfall Clause" proposal (O'Keefe et al., 2020) |
| **Destination-based levy on AI services** | Tax is based on where *users* are, not where the firm is registered | Firms cannot escape it by moving offshore | OECD Pillar Two (15% global minimum tax); digital services taxes |
| **Heritage/data collective royalty** | A share of AI revenue goes to a collective fund representing the cultural commons | Pricing an input that is currently free | Collecting societies such as VG Wort and ASCAP; private-copying levies |
| **Land and energy-siting value capture** | Data-centre land and grid-connection rents | A land tax does not distort land use | Georgist land value tax; Hong Kong's land-premium system |

**Finding 3: a fund alone is too slow.** Paying 10,000 RMB per person from fund returns at a 3% withdrawal rate needs **468T RMB, or 3.35× GDP**. Contributing 4% of GDP a year (4% real return, 3% growth) takes **24 years** to reach 1× GDP. **So the design is a hybrid:** current rent-tax revenue pays the dividend now, while the equity fund builds the permanent "founder's shares" over time. The fund replaces flow taxes step by step over 20–30 years. Alaska (PFD) and Norway (GPFG, 3% fiscal rule) are the working models.

> [!IMPORTANT]
> **Capitalization risk:** a universal dividend can be absorbed by rising rents in cities where housing supply is fixed. The tax-incidence formula h·η/(ε_s + ε_d) (housing budget share 0.3, income elasticity 0.7, demand elasticity 0.7) gives **23% of the dividend captured by landlords when supply elasticity is 0.2**, and **6% when it is 3.0** (Section 7.2). Pair the dividend with land value taxation and housing-supply reform.

### Pillar 2: a transition buffer (answers C2)
1. **Wage insurance:** pays 50% of the wage loss for 24 months after an AI-related displacement, with a cap. This raises r because it makes taking a lower-paid new job worthwhile. It also avoids two classic insurance problems. **Moral hazard:** ordinary unemployment insurance pays while you are *out* of work, which slightly lowers the incentive to find a job; wage insurance pays only once you are *re-employed*, so the incentive points the other way. **Adverse selection:** voluntary private wage insurance would mainly attract high-risk workers and then collapse; the program is therefore mandatory and social.
2. **Short-time work by default (Kurzarbeit):** firms automating more than a threshold share of tasks must offer reduced hours before layoffs. In 2009, Germany preserved roughly 400,000 jobs this way.
3. **Statutory hours indexed to AI productivity.** Hours needed to keep employment constant:

$$h_t = h_0\, e^{-(g_A - g_Y)t}$$

| Productivity growth / demand growth | 40 h → 32 h | 40 h → 28 h |
|---|---|---|
| 3% / 2% (today) | 22.3 yr | 35.7 yr |
| 5% / 2% (AI-accelerated) | **7.4 yr** | 11.9 yr |
| 8% / 3% (strong AI) | 4.5 yr | 7.1 yr |

**Deduction:** in AI-accelerated scenarios, a 4-day week becomes a **requirement for keeping employment constant**, not a perk, within one electoral cycle. Hours rules should be indexed to measured productivity rather than renegotiated each time. Raising r from 0.15 to 0.35 through these measures takes U\* from 28.6% to about 14.6% (Section 2.2). Pillar 1's dividend makes the remaining unemployment financially and socially bearable.

### Pillar 3: against lock-in, the "parasite" problem (answers C4)
**Game-theoretic core.** Firms and nations face a race. Let T = payoff from racing while the other side restrains = 10, R = payoff when both restrain = 7, P = payoff when both race = 3. If cheaters are caught with probability p, mutual restraint holds only when the discount factor (how much players value the future) satisfies:

$$\delta \;\ge\; \frac{T-R}{(T-R) + p\,(R-P)}$$

| Detection probability p | Required δ |
|---|---|
| 1.0 | 0.43 |
| 0.7 | 0.52 |
| 0.4 | 0.65 |
| 0.4, plus sanctions that cut a caught cheater's payoff to 0 | 0.52 |

**Deduction:** a "brake" is possible only if **detection is likely and punishment is costly**. Both can be engineered:
- **Compute can be verified physically:** most leading-edge logic chips come from a handful of fabs. Use chip registries, hardware attestation, and reporting of large training runs to push p toward 0.8–0.9.
- **Human fallback rule:** critical infrastructure (grid, payments, medicine, food logistics) must keep running at, say, ≥ 70% service for ≥ 30 days without frontier AI. Audit this every year. This keeps the "unplug" option open, so pulling the plug is no longer like a host stopping its own breathing.
- **Personal-level reward-circuit protection:** adopt design standards for AI companions and feeds (friction by default, limits for minors, transparent engagement metrics), the same way we regulate addictive products.
- An input levy (Finding 1) is too small to fund anything, but **it is a good brake**: a carbon-style Pigouvian price on compute that rises with risk tier, correcting an externality the market does not price.
- **Why efficiency gains alone will not slow the race (Jevons paradox):** if demand for compute has a price elasticity above 1, making intelligence 10× cheaper *raises* total compute spending. With elasticity 1.5, usage rises about 32× and total spending about 3.2× (Section 7.2). This gives a precise economic meaning to Feng Ji's image of society "feeding" the parasite: cheaper intelligence leads to more of it being consumed, not less.

### Pillar 4: dignity after meritocracy (answers C6)
Marie Jahoda's research on unemployment (1982) identifies five **latent functions** of a job beyond income: time structure, social contact, collective purpose, status, and activity. Losing a job removes all five, not just the paycheck. Policy has to replace each one:

| Latent function | Replacement institution |
|---|---|
| Time structure | Community programs on a predictable schedule, a voluntary civic-service year at any age |
| Social contact | Publicly funded "third places" (libraries, workshops, sports facilities), with an operating budget per neighbourhood |
| Collective purpose | **Contribution Accounts** that record care, mentoring, volunteering, open-source, and amateur science hours. They give public recognition and small top-ups, but they are **not** required to receive the dividend (that would undo C7) |
| Status | Public honours, civic roles, and juries open to everyone, not tied to employment |
| Activity | Lifelong learning aimed at curiosity and craft, not only employability |

Scale of what this would make visible: the ILO estimates unpaid care at about **16.4 billion hours per day, roughly 9% of world GDP** at minimum wage. Recognizing it is the most direct way to replace "being useful in production" with "contributing to people."

**Evidence that unconditional cash does not destroy motivation:**
- Finland (2017–18, 560 EUR/month): employment effects were negligible and wellbeing improved.
- Alaska PFD: no drop in employment, more part-time work (Jones & Marinescu).
- OpenResearch (2024, 1,000 USD/month for 3 years): hours fell by about 1.3–1.4 per week and employment by about 2 pp.
- Kenya (GiveDirectly long-term arm): more business formation.

### Pillar 5: rules for the creative economy (C5, Feng Ji's own field)
**Zipf model** (attention for the title ranked r is proportional to $1/r^s$):

| Number of titles N | Exponent s | Top-100 share | Share of the title ranked 1,000 |
|---|---|---|---|
| 10,000 (pre-AI) | 1.0 | 53.0% | 1.02 bp |
| 1,000,000 (AI flood) | 1.0 | 36.0% | 0.70 bp (**−32%**) |
| 1,000,000 + recommender concentration | 1.1 | 53.0% | 0.62 bp (**−39%**) |

**Deduction:** a flood of AI content plus a slight steepening of the recommendation curve gives exactly Feng Ji's "i shape". The top keeps its share, while each mid-tier title loses about 40% of its attention. Measures:
1. **Provenance standard** (C2PA-style signing plus a "human-made" certification label), which creates a premium market segment.
2. **Collective training royalty** paid to rights holders through collecting societies (part of the Pillar 1 stack).
3. **Discovery obligations for dominant platforms**: an audited share of recommendation slots for the long tail and new entrants, the way broadcast content quotas work.
4. **Public mid-tier commissioning funds** (modelled on national film and arts funds) for the middle tier the market no longer supports.

### Pillar 6: a global floor
AI rents concentrate in a small number of countries. **1% of world GDP (about 1.1T USD)** works out to:
- **134 USD per person per year** if paid to everyone, or
- **1,375 USD per year** if targeted at the poorest 800 million people. That is above the 3 USD/day extreme-poverty line (1,095 USD/yr).

Mechanism: a global "Windfall Clause" pool, financed through a coordinated minimum AI-rent tax modelled on the OECD's Pillar Two global minimum tax.

---

## 4. Trigger-based roadmap

```mermaid
flowchart LR
    P0["Phase 0, 2027-28<br/>Measure, legislate, pilot<br/>Dividend rule passed with D = 0"] --> P1["Phase 1<br/>Trigger: capital share +3pp<br/>or structural unemployment above 6%"]
    P1 --> P2["Phase 2<br/>Trigger: capital share +10pp"]
    P2 --> P3["Phase 3<br/>Trigger: capital share +20pp<br/>Work becomes optional"]
```

| Phase | Actions | Fiscal scale |
|---|---|---|
| **0 (now)** | National AI-labor statistics (δ, r, labor share, new-task share); dividend formula enacted; equity-issuance law; human-fallback audits; compute registry; provenance standard; **RCT pilots** | about 0.1–0.3% of GDP |
| **1** | Dividend switches on automatically; wage insurance; mandatory short-time work before layoffs; hours indexation begins | 1–3% of GDP |
| **2** | Equity fund scales up; Contribution Accounts; third-places budget; platform discovery obligations; global pool | 3–6% of GDP |
| **3** | Dividend at or above the subsistence floor; the fund increasingly replaces flow taxes | 9–12% of GDP (China) |

**Trigger rule (statistical).** Quarterly labor-share data is noisy (assume a standard deviation of about 0.8 pp). A naive "fire when above 3 pp" rule would trigger by accident. Instead, the statistics bureau runs a **CUSUM change-point test** (reference value k = 0.4 pp, threshold h = 3.2 pp). In simulation it gives **one false alarm every ~59 years**, and it detects a genuine 1 pp/year rise in the capital share after **about 6 quarters** (Section 7.3).

**Pilot design.** To detect a 2 pp change in employment from a 70% baseline (α = 0.05, power 0.8) with individual randomization, each arm needs **n ≈ 8,241 people**. Real pilots randomize whole villages or neighbourhoods, and people in the same cluster resemble each other. The design effect 1 + (m − 1)·ICC, with clusters of m = 50 people and an intra-cluster correlation of 0.05, raises this to **≈ 28,400 per arm (about 569 clusters)**. Testing 8 primary outcomes with a Bonferroni correction multiplies the sample by a further **1.63×**. Run pilots in 3–5 regions with different exposure to AI.

**KPI dashboard (published quarterly):** labor share; δ and r; median real wage; top-0.1% share of capital income; HHI of compute and of distribution; service level of critical systems without AI; mid-tier creator income; Jahoda-style wellbeing index among people without jobs.

---

## 5. Why act now: the decision-theory argument
Building the institutions costs about 0.3% of GDP a year for 5 years. Being unprepared in a severe scenario could cost about 8% of GDP a year for 5 years (the demand gap plus social disruption). Preparing is therefore worth it whenever

$$P(\text{severe}) > \frac{0.003}{0.08} \approx 3.8\%.$$

Hardly any serious forecaster puts the probability below 4%, so **building the machinery now is the rational choice even for AI skeptics**. Because the dividend is self-scaling, the plan **costs almost nothing if Feng Ji is wrong**.

---

## 6. Risks, counterarguments, and how to falsify the plan

| Risk or objection | Mitigation |
|---|---|
| "New jobs always appear": about 60% of 2018 US jobs were in occupations that did not exist in 1940 (Autor et al.) | The trigger design: if that holds again, $\Delta s_K \approx 0$ and D ≈ 0. **Falsifiable**: watch the new-task share |
| Capital flight and tax competition | Destination-based taxes, a coordinated minimum (modelled on OECD Pillar Two), equity issuance tied to market access |
| Measuring "AI rent" | Use the economy-wide capital-share shift (hard to game) instead of firm-by-firm attribution |
| Inflation | The dividend is a **transfer** funded by rent taxes, not new money. AI pushes prices down, which offsets it |
| Dividend absorbed by housing rents | Land value tax plus housing-supply reform (Pillar 1 warning) |
| Political capture of the fund | Norway-style independent governance, a fixed withdrawal rule, legally guaranteed per-person payment |
| Weaker work incentives | Evidence shows small effects (Section 3, Pillar 4). In Feng Ji's scenario, less paid work is the **goal**, not a cost |
| A great-power race undermines restraint | Pillar 3: raise detection p, add sanctions, keep the human fallback |

---

## 7. Statistical and economic foundations

### 7.1 Economic theory: which parameters decide whether Feng Ji is right

**(a) Elasticity of substitution between labor and AI capital (σ).** Use CES production, $Y=[\alpha L^{\rho}+(1-\alpha)(AK)^{\rho}]^{1/\rho}$ with $\rho=(\sigma-1)/\sigma$, calibrated so labor share is 0.55 today. As AI efficiency A rises:

| σ | A = 1 | A = 10 | A = 100 | Meaning |
|---|---|---|---|---|
| 0.5 | 0.55 | 0.92 | 0.99 | AI is a complement to labor; labor share *rises* |
| 1.0 | 0.55 | 0.55 | 0.55 | Cobb-Douglas; labor share is constant |
| 1.5 | 0.55 | 0.36 | 0.21 | AI substitutes for labor; labor share falls |
| 3.0 | 0.55 | 0.21 | 0.05 | Near-perfect substitution; this is Feng Ji's world |

**Deduction:** Feng Ji's claim is, in economic terms, the claim that **σ > 1 for cognitive work**. Estimates of the aggregate σ range from about 0.4–0.6 (Chirinko's survey; Oberfield & Raval) to about 1.25 (Karabarbounis & Neiman). The aggregate number hides the mechanism, though: inside an automated task, AI and labor are nearly perfect substitutes. Estimating σ separately for cognitive tasks is therefore the **single most important empirical project** in Phase 0.

**(b) Baumol cost disease, the strongest counterforce.** Take two sectors: an AI-intensive one (productivity growth 8%/yr) and a human-presence one such as care, teaching or live performance (0.5%/yr). If consumers treat their outputs as complements (substitution elasticity ε < 1), spending and jobs *move toward* the slow-productivity human sector:

| ε | Year 0 | Year 10 | Year 20 | Year 30 |
|---|---|---|---|---|
| 0.5 | 50% | 59% | 68% | 76% |
| 0.8 | 50% | 54% | 57% | 61% |
| 1.5 | 50% | 41% | 32% | 25% |

**Deduction:** a "higher ground" may still exist, but it is a **lateral** move into presence, care and trust work, not a move to harder thinking. This only happens if (i) those tasks stay hard to automate and (ii) ε < 1. Policy consequence: Pillar 2's reabsorption should build up capacity in care, health, education and live culture (training pipelines, licensing reform), because that is where the Baumol effect sends workers.

**(c) Concentration dynamics (Piketty).** The wealth-to-income ratio is β = s/g and the net capital share is α = r·β. Moving from (saving rate s = 0.12, growth g = 3%, return r = 5%) to an AI economy with (s = 0.20, g = 2%, r = 6%) raises β from 4 to 10 and α from **20% to 60%**. AI-driven saving and returns concentrate ownership on their own, even before any market power. This is why Pillar 1 relies on *ownership* (public equity) and not only on taxes.

### 7.2 Public finance, incentives and institutions

| Calculation | Result | Use in the plan |
|---|---|---|
| Saez optimal rate 1/(1 + a·e) | 50–73% for a = 1.5–2, e = 0.25–0.5; 100% for pure rents | Sets τ and the rent-tax rate |
| Laffer peak 1/(1 + e) | 80% at e = 0.25 | Upper bound; never tax past the peak |
| Harberger deadweight loss ½·e·τ²/(1−τ) | 5.9% of revenue at τ = 0.3; 14.9% at 0.5; 39.4% at 0.7 | Explains why τ is capped near 0.5–0.6 on broad bases |
| Housing incidence h·η/(ε_s + ε_d) | 23% (inelastic supply) down to 6% (elastic supply) of the dividend goes to landlords | Requires land value tax and supply reform |
| Jevons paradox | Elasticity 1.5: 10× cheaper → 32× usage, 3.2× spending | Efficiency gains alone will not slow the race |

| Concept | What it implies for the design |
|---|---|
| **Tinbergen rule** (you need at least as many policy instruments as targets) | There are six targets (income, speed, lock-in, meaning, creative economy, global), so one UBI cannot do the job. Hence six pillars |
| **UBI–negative income tax equivalence** (Friedman / Mirrlees) | A dividend D plus a flat tax t equals a negative income tax with break-even income D/t. The choice between them is presentation and administration, not economics |
| **Coase theorem and transaction costs** | Billions of data contributors cannot each bargain with AI firms. Collective licensing is the low-transaction-cost solution |
| **Ostrom's commons design principles** | Fund governance needs clear boundaries (citizens), participation, monitoring, graduated sanctions, and nested levels (local, national, global) |
| **Principal–agent problem** | Fund managers (agents) can drift from citizens' interests (principals). Use a narrow mandate, an independent board, full transparency and a fixed withdrawal rule |
| **Lucas critique** | Behavior changes once a policy exists, so past correlations mislead. That is why the plan uses RCT pilots and phased triggers instead of extrapolating |
| **Goodhart's law** ("a measure that becomes a target stops being a good measure") | The trigger uses the economy-wide capital share, computed by an independent statistics bureau and cross-checked against several KPIs, so no single firm can game it |

### 7.3 Statistics: uncertainty, distribution, triggers and learning

**(a) Monte Carlo uncertainty propagation** (100,000 draws; 10-year horizon; China). Assumed input distributions: capital-share shift ~ Triangular(2, 10, 30) pp; τ ~ Uniform(0.4, 0.6); real growth ~ Uniform(2%, 6%); δ ~ Triangular(1, 4, 8)%; r ~ Triangular(10, 30, 50)%; c_w ~ U(0.7, 0.9); c_k ~ U(0.2, 0.4).

| Output | Median | 90% interval | Probability statement |
|---|---|---|---|
| Dividend (RMB per person per year, 2025 prices) | 9,839 | [3,863, 19,477] | P(at or above the 9,000 floor) = **57%** |
| Structural unemployment U\* | 12.6% | [5.9%, 23.3%] | P(U\* > 10%) = **71%** |
| Demand gap remaining after the dividend | 3.2% of GDP | [1.1%, 7.0%] | Automatic fiscal stabilizers still needed |

> [!WARNING]
> These are statements about **assumed** inputs, not data-based forecasts. Their value lies in showing *how wide* the uncertainty is and *which input drives it*. Every distribution should be replaced with estimates from Phase 0 data.

**(b) Global sensitivity analysis** (Spearman rank correlation of each input with the output): the dividend depends mainly on the capital-share shift (**ρ = +0.94**), much more than on τ (+0.23) or growth (+0.22). U\* depends on δ (+0.76) and r (−0.61). **Value-of-information conclusion:** the most valuable statistical investment is measuring the capital share accurately and promptly. The most valuable policy lever on unemployment is r (reabsorption), because δ is driven by technology.

**(c) Distributional simulation** (synthetic population of 100,000; lognormal labor income, Pareto-distributed capital ownership with a = 1.5):

| Scenario | Gini | Top-1% income share | Poverty rate (< 50% of pre-AI median) |
|---|---|---|---|
| Pre-AI (labor share 0.55, unemployment 5%) | 0.342 | 9.3% | 7.8% |
| Post-AI, no dividend (labor share 0.35, unemployment 15%) | **0.388** | 12.8% | **10.8%** |
| Post-AI + dividend, τ = 0.5 (10% of GDP) | 0.345 | 11.0% | 7.6% |
| Post-AI + dividend, τ = 0.7 (14% of GDP) | 0.328 | 10.3% | 6.6% |

**Deduction:** τ = 0.5 almost exactly **restores pre-AI inequality and poverty** despite a 20 pp loss of labor share. This matches the τ ≈ 0.5 obtained from the demand and optimal-tax arguments. The synthetic population understates real top-income concentration, so treat the *direction and rough size* as robust, not the decimals.

**(d) Trigger reliability (CUSUM).** Simulation, 3,000 runs per setting:

| Threshold h | False-alarm interval | Time to detect a 1 pp/yr ramp |
|---|---|---|
| 3.2 pp | ~59 years | ~6.2 quarters |
| 4.0 pp | ~82 years | ~6.9 quarters |

**(e) Bayesian test of Feng Ji's hypothesis.** H_F (Feng Ji is right): employment in new kinds of jobs grows 0 pp/yr. H_H (history repeats): it grows 0.5 pp/yr. Annual measurement noise is 0.4 pp and the prior is 50/50. Median posterior probability of H_F:

| Year | 1 | 2 | 3 | 4 | 5 | 8 |
|---|---|---|---|---|---|---|
| If Feng Ji is right | 0.68 | 0.82 | 0.91 | **0.95** | 0.98 | 1.00 |
| If history repeats | 0.32 | 0.17 | 0.09 | **0.04** | 0.02 | 0.00 |

**Deduction:** with good new-task statistics, **the question becomes decidable with 95% confidence within about 4 years**, roughly one five-year planning cycle. Phase 0's measurement program is therefore part of the solution, not paperwork.

### 7.4 Causal identification and measurement (the econometric agenda)

| Question | Method | Notes |
|---|---|---|
| Does AI exposure reduce regional employment and wages? | **Shift-share (Bartik) instrument**: regional occupation mix × occupation-level AI-exposure scores (Felten et al. AIOE; Eloundou et al. 2023) | Report exposure-share diagnostics (Goldsmith-Pinkham et al.) |
| What happens to firms and workers after AI adoption? | **Staggered difference-in-differences / event study** with heterogeneity-robust estimators (Callaway–Sant'Anna; Sun–Abraham) | Plot pre-trends; test parallel trends |
| Effect of a regional pilot | **RCT** first; **synthetic control** for non-randomized regions | Pre-registered analysis plan; open microdata |
| Do firms dodge the equity-issuance threshold? | **Regression discontinuity** at the size threshold plus a **bunching estimator** | Bunching just below the threshold means avoidance; adjust the design |
| Who gains and who loses? | **Quantile treatment effects**, heterogeneity by age, skill and region | Averages hide the losers |
| Is the labor share measured correctly? | Split self-employment income (Gollin adjustment); measurement-error models; state-space filtering of quarterly data | Feeds the CUSUM trigger |
| Is real welfare measured correctly? | Hedonic quality adjustment for AI-made goods; adjust GDP for the value of free digital services (Brynjolfsson et al., "GDP-B") | Index the dividend to a quality-adjusted price index, so measured AI deflation is not overstated |

---

### Bottom line
Feng Ji's question can be answered in practice once his claims are written as measurable quantities. The pieces are: Δs_L, δ and r, σ, the Zipf exponent, and the race payoffs. From these, the plan follows:
1. A **self-scaling dividend** financed by taxing **rents at bottlenecks**, not inputs.
2. A **public equity stake** that turns the "founder's shares" into actual legal ownership.
3. **Hours indexed to productivity**, plus wage insurance, to absorb the speed of change.
4. **Verifiable compute governance** and a **human fallback**, so stepping on the brake stays possible.
5. **Institutions that supply meaning** without requiring people to prove their usefulness.
6. **A statistical measurement program** (σ estimation, CUSUM triggers, Bayesian testing, causal identification) that can settle within about 4 years whether Feng Ji's prediction is coming true, while the self-scaling design keeps the cost near zero if it is not.
