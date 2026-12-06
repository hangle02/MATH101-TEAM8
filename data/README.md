# Data

Every file in this folder is listed below with its source, retrieval date, license or terms, processing steps and caveats.
All files were retrieved on **2026-12-05**. **No file in this folder is simulated.** No value was interpolated or digitized by us.
Where we made an assumption (for example 1 g = 1 ml), the file and this README say so.

See `docs/data_sources.md` for the ranked recommendation (which dataset to use for which model) and the verification log.

---

## `caffeine_by_size.csv` — linear model `C = a·x`

Columns: `source_id, brand_or_source, drink, size_label, volume_ml, caffeine_mg, original_volume_unit, notes`.
14 rows from 3 sources. Filter by `source_id`. Fit each source separately (one drink type per fit).

### `source_id = starbucks_uk_2026` (4 rows, recommended for the linear fit)
- **Caffeine (mg):** Starbucks Coffee Company UK. *Nutrition & Allergen Guide, Autumn Beverages, September–November 2026, Version 17/08/26* (file `AUT_26_UK_AllergenBook_CORE_BEVERAGE_v02.pdf`).
  URL: https://www.starbucks.co.uk/sites/starbucks-uk-pwa/files/2026-08/AUT_26_UK_AllergenBook_CORE_BEVERAGE_v02.pdf
- **Volume (ml):** Starbucks Coffee Australia, "Brewed Coffee" product page, size selector (Short 237 mL, Tall 354 mL, Grande 473 mL, Venti 591 mL).
  URL: https://www.starbucks.com.au/product/brewed-coffee
- **License/terms:** corporate documents, free to read, no open license ("All Rights Reserved" on the AU page). We quote a few numbers with a citation for an educational project.
- **Processing:** we extracted the text of the PDF and copied the last numeric column (Caffeine, mg) of the four "Freshly Brewed Coffee – Pike Place" rows. We matched each size to the mL value on the AU page by size name.
- **Caveats:**
  - Only 4 points, below our target of 6 or more.
  - The volumes come from a different Starbucks market's page than the caffeine values. The UK PDF gives no volumes.
  - The AU nutrition table labels the smallest size "Short (273mL)", which conflicts with the 237 mL in its own size selector. We use 237 mL (= 8 US fl oz) and treat 273 as a typo.
  - Caffeine per ml is not constant: 0.556 / 0.593 / 0.538 / 0.549 mg/ml (Short/Tall/Grande/Venti).
  - The PDF URL is seasonal and will change. Keep a local copy if the team needs to re-check it.
  - The Starbucks Ireland guide (https://www.starbucks.ie/sites/starbucks-ie-pwa/files/2025-04/Bev%20nut.pdf) gives the same Tall/Grande/Venti values (209.8/254.6/324.2 mg). It adds no independent points, so it is not included.

### `source_id = usda_fndds_2710375` (7 rows) and `usda_sr_171890` (3 rows), baseline only
- **Source:** U.S. Department of Agriculture, Agricultural Research Service. FoodData Central.
  - "Coffee, brewed", FNDDS, fdcId 2710375, published 2024-10-31: https://api.nal.usda.gov/fdc/v1/food/2710375?api_key=DEMO_KEY (web view https://fdc.nal.usda.gov/food-details/2710375)
  - "Beverages, coffee, brewed, prepared with tap water", SR Legacy, fdcId 171890, published 2019-04-01: https://api.nal.usda.gov/fdc/v1/food/171890?api_key=DEMO_KEY
- **License:** public domain / CC0 1.0 (FDC API guide, https://fdc.nal.usda.gov/api-guide). Cite FoodData Central as the source.
- **Processing:** caffeine 40.0 mg per 100 g (both records). `caffeine_mg = 0.40 × gramWeight` for each listed portion. `volume_ml` is set to the gram weight, which assumes a density of 1 g/ml (water is 99.4 % of the drink). `original_volume_unit = g`. We dropped the FNDDS portion "Quantity not specified" (360 g) because it repeats "1 small".
- **Caveats:** these values are **derived, not measured per cup**. Every row is exactly proportional, so a fit returns `a = 0.40` with zero residual. Use them only as a reference value or a test case for the code, not as the main dataset. Note also that "1 large" and "1 small pot" are both 600 g.

---

## `theoph.csv` — R built-in `Theoph` (theophylline, not caffeine)

- **Source:** R Core Team, `datasets::Theoph`. The data come from Boeckmann AJ, Sheiner LB, Beal SL (1994), *NONMEM Users Guide, Part V*, NONMEM Project Group, UCSF (study by Dr. Robert Upton).
  Downloaded from the Rdatasets mirror: https://vincentarelbundock.github.io/Rdatasets/csv/datasets/Theoph.csv (documentation: https://vincentarelbundock.github.io/Rdatasets/doc/datasets/Theoph.html, https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Theoph.html).
- **License:** distributed with R (GPL). The Rdatasets README says the data license "could not be definitively determined" and that the datasets are understood to be free to redistribute.
- **Processing:** we dropped the `rownames` column and renamed the columns with units: `Subject, Wt_kg, Dose_mg_per_kg, Time_h, conc_mg_per_L`. 132 rows (12 subjects × 11 times). We checked that the values are identical to `Theoph` in a local R installation (`all.equal` TRUE for `Time` and `conc`, and the subject labels match).
- **Caveats:** this is **theophylline**, a related methylxanthine (and a minor caffeine metabolite), not caffeine. Serum, single oral dose. Subject 1 has a non-zero value at t = 0 (0.74 mg/L).

## `theoph_subject1_elimination.csv`

- **Derived from** `theoph.csv`: Subject 1 rows from the peak (1.12 h, 10.5 mg/L) onward. 8 rows (the peak and 7 later points).
- Columns: `time_h` (original time), `time_since_peak_h = time_h − 1.12` (rounded to 2 decimals), `conc_mg_per_L`.
- **Caveat:** Subject 1 has an unusually flat elimination phase (rough log-linear half-life about 14 h). Other subjects give about 7–10 h (searcher's calculation, not re-checked).

---

## Caffeine concentration–time data (exponential model)

The three files below have columns `time_h, concentration, unit, matrix, dose_mg, source_id`.
They are **mean curves digitized from published figures by the PK-DB team** (Matthias König's group) and posted as tab-separated tables on FAIRDOMHub, study 631 "PKDB Caffeine Study" (https://fairdomhub.org/studies/631).
We downloaded these tables. We did not digitize anything ourselves.
Database citation: Grzegorzewski J, et al. (2021). PK-DB: pharmacokinetics database for individualized and stratified computational modeling. *Nucleic Acids Research* (PMID 33151297).

> **License warning (applies to all three files).** The FAIRDOMHub pages for data files 2992 and 2997 say: "No license – no permission to use unless the owner grants a licence". File 2989 is listed as "License Not Specified". The CC-BY-4.0 notice on FAIRDOMHub covers only the site metadata, not the files.
> Before the repository is made public or the data are redistributed, the team should either (a) ask the owner (Matthias König) for permission, or (b) re-digitize the figure from the original paper with WebPlotDigitizer (Healy 1991 is free on PMC, PMC245075), or (c) keep the repository private. Always cite both the original paper and the PK-DB digitization.

### `caffeine_pk_healy1991.csv` (17 rows) — recommended for the exponential fit
- **Original study:** Healy DP, Schoenle JR, Stotka J, Polk RE. Lack of interaction between lomefloxacin and caffeine in normal volunteers. *Antimicrob Agents Chemother.* 1991;35(4):660–664. doi:10.1128/AAC.35.4.660. PMID 2069371. PMCID PMC245075.
- **Download:** https://fairdomhub.org/data_files/2997/download (file `Healy1991.csv`; metadata page https://fairdomhub.org/data_files/2997).
- **Design (from the PubMed abstract):** 16 healthy non-smoking men, 200 mg oral caffeine on days 3–5, plasma sampled for 48 h after the **last** dose. This file is the placebo arm (caffeine without lomefloxacin). Published caffeine half-life (placebo): 4.8 ± 1.1 h. Published Cmax: 4.35 ± 0.63 µg/ml.
- **Processing:** kept `time` → `time_h` and `caf` → `concentration`. Dropped the SD/SE and paraxanthine columns. Unit mg/L (the abstract reports µg/ml, which equals mg/L).
- **Caveats:** this is the profile after the third daily dose, not a single dose, so t = 0 is 0.15 mg/L (left over from earlier doses). The last point (48 h) is 0.0. Mean curve digitized from a figure. The curve peak (4.13 at 0.75 h) is lower than the published mean Cmax (4.35) because the mean of individual peaks is larger than the peak of the mean curve.

### `caffeine_pk_perera2011.csv` (10 rows) — second example
- **Original study:** Perera V, Gross AS, Xu H, McLachlan AJ. Pharmacokinetics of caffeine in plasma and saliva, and the influence of caffeine abstinence on CYP1A2 metrics. *J Pharm Pharmacol.* 2011;63(9):1161–1168. doi:10.1111/j.2042-7158.2011.01326.x. PMID 21827488.
- **Download:** https://fairdomhub.org/data_files/2989/download (metadata https://fairdomhub.org/data_files/2989).
- **Design:** 30 healthy male subjects, single 100 mg oral caffeine dose after 24 h of caffeine abstinence. Plasma.
- **Processing:** kept `time` and `caf`. Dropped SD/SE and paraxanthine columns.
- **Caveats:** **the unit is not stated** in the CSV and was not checked in the paper, which is closed access. mg/L is assumed from the magnitudes. The peak is flat between 0.5 and 2 h. The SD is large relative to the mean. Mean curve digitized from a figure.

### `caffeine_pk_kaplan1997.csv` (24 rows: 12 at 250 mg, 12 at 500 mg) — backup
- **Original study:** Kaplan GB, et al. Dose-dependent pharmacokinetics and psychomotor effects of caffeine in humans. *J Clin Pharmacol.* 1997;37(8):693–703. doi:10.1002/j.1552-4604.1997.tb04356.x. PMID 9378841.
- **Download:** https://fairdomhub.org/data_files/2992/download (file `Kaplan1997.csv`; metadata https://fairdomhub.org/data_files/2992).
- **Design:** 12 healthy volunteers, crossover, oral 250 mg and 500 mg. The abstract reports plasma concentrations and **nonlinear kinetics** (longer half-life at 500 mg).
- **Processing:** kept `dose` → `dose_mg`, `time`, `caf`. Dropped paraxanthine, theobromine and theophylline columns. Filter by `dose_mg`. The 250 mg arm is preferred.
- **Caveats:** the `study` column in the source file wrongly says "Healy1991". The doses and design match Kaplan 1997, so we treat it as a label error. Unit not stated (mg/L assumed). No SDs. Data only go to 8 h (about 2 half-lives). The first point after the 0.5 h peak drops steeply.

### `healy1991_elimination.csv` (14 rows) — the exact data used for the exponential fit
- **Derived from:** `caffeine_pk_healy1991.csv` (Healy et al., 1991; see above).
- **Processing:** produced by `src/data.py::elimination_phase` — keep rows from the concentration peak (4.13 mg/L at 0.75 h) onward; add `time_since_peak_h = time_h − 0.75`. No values changed. The 48 h point (0.0 mg/L) is kept.
- **Use:** `A = 4.13` mg/L (first row), fit `a` on `time_since_peak_h` vs `concentration`.
