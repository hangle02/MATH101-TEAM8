# MATH101 — Team 8

**Project 2: How does a computer learn? Gradient descent**
Topic: *How long does your coffee stay in your body?*

## Documents
- [Course guideline](docs/Math_101_Project_Guidelines.pdf) — Project 2 is on pages 3–4
- [Project plan](docs/Project2_Plan.md) — scope, timeline, requirements checklist
- [Task assignment](docs/Project2_Task_Assignment.md) — tasks per member, deadlines, dependencies
- [Caffeine proposal](docs/Project2_Caffeine_Proposal.md) — models, data, assumptions, limitations
- [Report](report/main.tex) — the single report (LaTeX); figures are read from `figures/`. Build: `cd report && tectonic main.tex`
- [Data sources](docs/data_sources.md) — ranked datasets, verification, literature values; per-file details in [data/README.md](data/README.md)

## Data
- **Exponential model (main):** Healy et al. (1991), 200 mg oral caffeine, plasma concentration 0–48 h — `data/caffeine_pk_healy1991.csv`
- **Linear model (main):** Starbucks UK brewed coffee by cup size — `data/caffeine_by_size.csv`
- Note: the PK CSVs (via FAIRDOMHub/PK-DB) carry no explicit license; fine for this internal class project — always cite the original paper and the PK-DB digitization.

## Folder structure (planned)
```
docs/        documents, plan, proposal
data/        data (CSV) + notes on sources and processing
notebooks/   Jupyter notebooks implementing gradient descent
src/         shared Python code
figures/     exported figures for report and poster
demo/        interactive demo (QR code on poster)
report/      written report
poster/      poster
```

## Code
```
src/gd.py          hand-written gradient descent (full history of a_n, L(a_n), L'(a_n))
src/models.py      losses L(a) and hand-derived L'(a): quadratic, a^2+e^a, two-minima (1.4), linear, exponential
src/data.py        dataset loaders (main datasets, elimination-phase cut)
src/limitations.py basin map and random restarts for Component 1.4
src/plot_style.py  shared figure style; save() writes figures/<name>.png
tests/             checks of the derivatives and the GD loop
notebooks/01_core_math.ipynb    Component 1.1-1.3 theory + its check on the coffee losses
notebooks/02_local_minima.ipynb Component 1.4: two local minima, basins, random restarts
notebooks/03_linear_fit.ipynb   linear model on Starbucks data
notebooks/04_exp_fit.ipynb      exponential model on Healy 1991 + bedtime application
demo/index.html                 interactive demo (T5.3): step-by-step GD on both models (a0, eta, tangent, loss per step), then cup size + bedtime -> latest coffee; open in any browser, no install
```

## Setup
```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -q            # run the checks
.venv/bin/jupyter lab                    # open the notebooks
```
