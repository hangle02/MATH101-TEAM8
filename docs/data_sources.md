# Data sources: ranked recommendation (Project 2, caffeine)

Retrieval date for everything below: **2026-12-05**. File-level details (processing, licenses, caveats) are in `data/README.md`.
Numbers marked "our check" were computed from the CSVs in `data/` with a quick log-linear or closed-form calculation. They are cross-checks only, **not** the gradient-descent result the project requires.

## 1. Linear model `C = a·x` (caffeine in mg vs serving volume in ml)

### Recommended primary: Starbucks brewed coffee (Pike Place), 4 sizes
- File: `data/caffeine_by_size.csv`, `source_id = starbucks_uk_2026`.
- Short 237 ml → 131.7 mg; Tall 354 → 209.8; Grande 473 → 254.6; Venti 591 → 324.2.
- Why: one drink, one recipe, one brew strength across sizes, so a line through the origin is physically justified (no coffee means no caffeine). Official tabulated values.
- Our check: `a_* = Σxy / Σx² = 0.5534 mg/ml`. `c = (1/m) Σx² ≈ 1.886 × 10⁵`, so GD converges only for `0 < η < 1/c ≈ 5.3 × 10⁻⁶`. Consider rescaling x (for example to litres or 100 ml) for the learning-rate experiments.
- Weaknesses: only 4 points (target was 6 or more). Caffeine values are from the UK guide; volumes are from the Australian page.

### Backups
1. **USDA FoodData Central, brewed coffee** (`usda_fndds_2710375`, 7 rows; `usda_sr_171890`, 3 rows). Public domain. Exactly 0.40 mg/g by construction, so the fit is trivially perfect. Use as a reference value ("a typical home brew has 0.40 mg/ml, Starbucks about 0.55 mg/ml") or as a test case for the GD code.
2. **Starbucks Australia brewed-coffee page** (https://www.starbucks.com.au/product/brewed-coffee): approximate caffeine **ranges** per size (Short 130–180, Tall 195–270, Grande 260–360, Venti 340–475 mg). Not put in the CSV because the values are ranges, not single numbers. Useful in the discussion: the brand itself says caffeine varies a lot.

### Rejected or not used
| Candidate | Reason |
|---|---|
| Espresso-based drinks (latte, latte macchiato, Americano) at Starbucks UK/AU/IE | Caffeine goes up in whole espresso shots, not with volume (for example Starbucks AU Caffe Latte 75/75/150/150 mg; UK Latte Macchiato Tall and Grande both 89.1 mg). A line through the origin is the wrong model. Good only as a "where the model fails" example. |
| Ludwig et al. 2014, *Food & Function* 5(8):1718–1726, doi:10.1039/c4fo00290c (CC BY 3.0) | Real measured cappuccino/espresso data from many cafés, but table values were not independently verified (garbled PDF extraction; publisher HTML returned 403). Espresso caffeine depends on grams of coffee, not volume. **Could be added after a team member checks Table 6 (cappuccinos) by hand.** |
| Dunkin' newsroom 2020 | Only 2 verified endpoints (180 mg small, 330 mg extra-large); middle sizes and volumes not verified; not proportional. |
| McCusker et al. 2003, *J Anal Toxicol* 27(7):520–522 | Table rows not accessible (paywall). Mostly one size (16 oz). Good to cite for variability (same outlet 259–564 mg over 6 days, from the abstract). |
| Mayo Clinic chart | One size per drink; only a sanity check (brewed 96 mg / 237 ml ≈ 0.405 mg/ml, close to USDA). |
| Tim Hortons, Costa, Pret, McDonald's | No official per-size caffeine table found or opened. |

## 2. Exponential model `y = A·e^{a·t}` (elimination phase only)

### Recommended primary: Healy et al. 1991, caffeine 200 mg oral, plasma, 0–48 h
- File: `data/caffeine_pk_healy1991.csv` (17 rows; peak 4.13 mg/L at 0.75 h; 12 later points with y > 0, plus a 0.0 at 48 h).
- Why: **real caffeine** (not a proxy), units confirmed (µg/ml = mg/L in the abstract), longest elimination phase, smooth decay, and a published half-life to compare with (4.8 ± 1.1 h).
- Our check (log-linear, from the peak): slope ≈ −0.131 /h, half-life ≈ 5.2–5.3 h.
- Caveats: profile after the third daily dose (t = 0 baseline 0.15 mg/L); mean curve digitized by PK-DB; **license reserves rights** (see section 6).

### Backups
1. **Perera et al. 2011**, 100 mg single dose, n = 30, plasma, 0–24 h (`data/caffeine_pk_perera2011.csv`). Peak 1.46 at 1.0 h, 7 post-peak points. Our check: half-life ≈ 6.3 h. Unit not stated (mg/L assumed). Flat top.
2. **Kaplan et al. 1997**, 250 mg arm (`data/caffeine_pk_kaplan1997.csv`, `dose_mg = 250`). Peak 6.64 at 0.5 h, 10 post-peak points to 8 h. Our check: half-life ≈ 3.9–4.1 h. Short window; unit not stated; 500 mg arm is nonlinear according to the authors (our quick check gives 3.5–4.1 h, so the nonlinearity is not visible in these mean points).
3. **R `Theoph`** (`data/theoph.csv`, `data/theoph_subject1_elimination.csv`). Clean, citable, 12 subjects, but **theophylline, not caffeine**. Subject 1 check: half-life ≈ 13.5–14.2 h, much longer than caffeine. Good for practising the code and for showing individual variation. **Decision (2026-12-05): the team adopted Healy 1991 as the main exponential dataset; Theoph is a backup.** Plan, proposal, task assignment and `CLAUDE.md` are updated accordingly.

### Rejected or not used
| Candidate | Reason |
|---|---|
| Tanaka et al. 2014 (FAIRDOMHub data_file 2990) | Not independently verified; n = 4; baseline 1.27 mg/L at t = 0; only 5 post-peak points to 8 h. |
| PK-DB REST API (https://pk-db.com/api/v1/) | 105 caffeine studies, but time-course tables came back **empty** without a login. A team member could create an account and retry. |
| White et al. 2016 (PMC4898153), Sadek et al. 2017 (PMC5724581) | Concentrations only in figures; tables give PK parameters. Used as literature cross-checks below (not independently re-verified). |
| `Indometh` (R) | Intravenous, not oral; different drug; multi-exponential decay. |
| Hetzler 1990 (FAIRDOMHub) | Peak at 5 min and data only to 3 h. |

## 3. Literature values for cross-checking the fitted half-life

| Value | Source | Verified? |
|---|---|---|
| Adult half-life ≈ 5 h; reduced up to 50 % in smokers; ≥ 15 h in pregnancy (3rd trimester); peak 30 min–2 h; bioavailability ≈ 100 %; Vd 0.6 L/kg; metabolism mainly CYP1A2 | DrugBank DB00201 (CC BY-NC 4.0), read via PubChem CID 2519: https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/2519/JSON?heading=Biological+Half-Life | Yes (re-checked) |
| Plasma half-life 3–5 h in adults; 100 mg caffeine as coffee gives a peak of about 1.5–1.8 µg/ml after 50–75 min | HSDB, citing ASHP *Drug Information* 2013 p. 2569, via PubChem CID 2519 | Yes |
| Half-life 3–7 h in adults; about 80 % to paraxanthine, 10 % theobromine, 4 % theophylline | T3DB via PubChem CID 2519 | Yes |
| Placebo-arm half-life 4.8 ± 1.1 h; Cmax 4.35 ± 0.63 µg/ml (200 mg) | Healy et al. 1991, PubMed abstract PMID 2069371 | Yes |
| Non-smokers 6.0 h vs smokers 3.5 h | Parsons WD, Neims AH. *Clin Pharmacol Ther* 1978;24(1):40–45. PMID 657717 | Abstract only, not re-checked |
| Half-life range 2.7–9.9 h; tmax 29.8 min (solution); F = 108 % | Blanchard J, Sawers SJ. *Eur J Clin Pharmacol* 1983;24(1):93–98. PMID 6832208 | Abstract only, not re-checked |
| Dose-independent (first-order) kinetics at normal intake | Bonati M, et al. *Clin Pharmacol Ther* 1982;32(1):98–106. PMID 7083737 | Abstract only, not re-checked |
| t1/2 ≈ 408–455 min (about 6.8–7.6 h) for 160 mg in coffee/energy drink | White JR Jr, et al. 2016, PMC4898153, Table 1 | Not re-checked |
| Beverage t1/2 4.70 h, λz 0.152 /h (50 mg) | Sadek et al. 2017, PMC5724581, Table 2 | Not re-checked |
| Oral contraceptives: 4.0 → 9.0 h | Meyer FP, et al. 1988, PMID 2464882 | Abstract only, not re-checked |
| Pregnancy: 9.4 ± 0.6 h | Ortweiler W, et al. 1985, PMID 4084271 | Abstract only, not re-checked |
| Healthy adults "between 3 and 7 hours" | Wikipedia "Caffeine" (secondary; do not cite as primary) | Opened by searcher |

Expected fitted `a` for caffeine: roughly −0.10 to −0.23 /h (half-life 3–7 h). For Healy 1991 we expect about −0.13 /h.

## 4. "Can sleep" threshold `N`: suggested justification

No source gives a plasma or body-content threshold in mg that is "safe for sleep". The two best sources give **timing** advice, which we can translate with our fitted model:
- **Drake C, Roehrs T, Shambroom J, Roth T.** Caffeine effects on sleep taken 0, 3, or 6 hours before going to bed. *J Clin Sleep Med* 2013;9(11):1195–1200. doi:10.5664/jcsm.3170. PMID 24235903 (free on PMC3805807). 400 mg at 6 h before bed still cut total sleep time by more than one hour; authors advise no substantial caffeine for at least 6 h before bed. (Abstract and AASM press release opened by the searcher; not re-checked; exact minutes per condition not retrieved.)
- **Gardiner C, et al.** The effect of caffeine on subsequent sleep: a systematic review and meta-analysis. *Sleep Med Rev* 2023;69:101764. doi:10.1016/j.smrv.2023.101764. PMID 36870101. Caffeine reduced total sleep time by 45 min; coffee (107 mg per 250 ml) should be taken at least **8.8 h** before bedtime. (Abstract only; not re-checked.)

Suggested approach: take Gardiner's 107 mg coffee and 8.8 h, compute how much remains with our fitted half-life (for a 5 h half-life: 107 · 2^(−8.8/5) ≈ 32 mg), and present `N` as an **assumption derived from this source**, not as a measured threshold. State this clearly in the report.

## 5. Open TODOs for the team

1. **License (blocking before the repo goes public):** ask Matthias König (PK-DB / FAIRDOMHub study 631) for permission to use the digitized caffeine curves, **or** re-digitize Healy 1991 Figure (free on PMC245075) ourselves with WebPlotDigitizer and cite that. Note: the GitHub remote may be public.
2. Confirm Perera 2011 and Kaplan 1997 concentration units in the full papers (needs library access).
3. Linear model: decide whether 4 Starbucks points are enough. If not, check Ludwig 2014 Table 6 (cappuccinos, CC BY 3.0) by hand against the publisher version, or find another chain's official per-size brewed-coffee table.
4. Verify the Starbucks cup volumes (237/354/473/591 ml) on a second official page, and save a copy of the seasonal UK PDF.
5. WebPlotDigitizer candidates (figures only, no tables): White et al. 2016 (PMC4898153, 160 mg coffee, n = 24); Sadek et al. 2017 (PMC5724581, 50 mg beverage). Only digitize if a second caffeine curve is needed; label results "digitized by Team 8".
6. Optional: create a PK-DB account and retry the time-course download (many open-licence caffeine studies, for example Tanaka 2014, Turpault 2009, Lelo 1986).
7. Retrieve Drake 2013 full text (PMC3805807) for the exact sleep-time numbers, if the threshold section needs them.

## 6. How we verified

Each source was found by a search agent and then re-opened by a separate verification step that downloaded the file itself and compared values.

**Independently re-checked (values confirmed):**
- Starbucks UK Autumn 2026 guide (PDF downloaded and text-extracted; all four brewed-coffee values match).
- Starbucks Australia brewed-coffee and caffe-latte pages (volumes and caffeine ranges).
- USDA FDC records 2710375 and 171890 (API JSON) and the FDC license text.
- FAIRDOMHub data files 2989 (Perera 2011), 2992 (Kaplan 1997) and 2997 (Healy 1991): CSVs downloaded; metadata/license pages opened; PubMed abstracts for PMIDs 21827488, 9378841, 2069371 opened (matrix "plasma" and Healy units confirmed).
- Rdatasets `Theoph.csv`, its doc page and the Rdatasets README license; values also matched against local R `datasets::Theoph` when building `data/theoph.csv`.
- PubChem CID 2519 (DrugBank, HSDB, T3DB text).

**Not independently re-checked (use with care or verify first):** Ludwig 2014 tables; Dunkin' sizes; McCusker 2003 tables (not accessed); Mayo chart; Tanaka 2014 CSV; PK-DB API; White 2016 and Sadek 2017 tables; all literature abstracts in section 3 marked "not re-checked"; Drake 2013 and Gardiner 2023.

**Could not be opened:** McCusker 2003 full text, RSC publisher HTML for Ludwig 2014, Nehlig 2018 full text (Pharmacol Rev), IOM 2001 report, StatPearls, cspi.org, mayoclinic.org, caffeineinformer.com, Dunkin' US menu pages (geo-blocked).
