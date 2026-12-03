# Post-AI Era Plan: Answering Feng Ji's "Most Important Question"

A quantified, step-by-step policy plan responding to Feng Ji's (冯骥, Game Science / *Black Myth: Wukong*) November 2026 essay 《后AI时代最重要的问题》 ("The Most Important Question in the Post-AI Era").

The plan turns the essay's claims into measurable economic quantities:
- labor's share of income,
- how fast AI displaces workers and how fast they find new work,
- how easily AI substitutes for human labor (elasticity of substitution σ),
- the payoffs in an AI race between firms or nations.

From these it derives a six-pillar response. Every figure is reproducible with the models in this repository.

## Contents

| Path | Description |
|---|---|
| [docs/post_ai_plan.md](docs/post_ai_plan.md) | The full plan: problem formalization, core models, six pillars, trigger-based roadmap, decision-theory case, risks, and the statistical and economic foundations (Section 7) |
| [models/postai_model.py](models/postai_model.py) | Core model: steady-state unemployment, demand gap, automatic Civilization Dividend, sovereign-fund arithmetic, compute-levy limits, hours indexation, repeated-game analysis, Zipf attention model, RCT power, decision theory, global floor |
| [models/postai_stats_econ.py](models/postai_stats_econ.py) | Extensions: CES labor share, Baumol two-sector model, Saez, Laffer and Harberger tax bounds, Monte Carlo uncertainty with Spearman sensitivity, Gini and poverty simulation, CUSUM trigger test, Bayesian hypothesis test, cluster-RCT design, housing incidence, Jevons paradox, Piketty dynamics |
| [results/](results/) | Captured output of both models |

## The six pillars

1. **Automatic Civilization Dividend.** $D_t = \tau \cdot \max(0, \Delta s_K) \cdot Y_t / N_t$. It pays out in proportion to how far income has shifted from labor to capital, and it is financed by taxing rents at AI bottlenecks (chips, energy, distribution, model weights) plus a public equity stake.
2. **Transition buffer.** Wage insurance, short-time work instead of layoffs, and statutory hours indexed to productivity.
3. **Protection against lock-in.** Verifiable compute governance (higher detection probability plus sanctions) and a requirement that critical systems keep working without AI.
4. **Dignity after meritocracy.** Institutions that provide the five non-income functions of a job identified by Marie Jahoda; Contribution Accounts.
5. **Creative-economy rules.** Content provenance, collective training royalties, and discovery obligations for dominant platforms.
6. **Global floor.** A pool of 1% of world GDP for the poorest 800 million people.

## Reproduce

Both scripts use only the Python 3 standard library. The second uses a fixed random seed.

```bash
python3 models/postai_model.py
python3 models/postai_stats_econ.py
```

## Caveats

- The source essay was read through press summaries, not the original text.
- Inputs are rounded public figures and **assumed** distributions. The models show sizes, speeds and sensitivities; they are not forecasts.
- Replace the assumptions with your own estimates and rerun the scripts.
