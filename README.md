# Canadian Drug Products Database

SQL analysis of Health Canada's Drug Product Database (DPD): which companies and therapeutic areas account for the most drug products approved in Canada, and how the mix of psychiatric drugs has changed since the 1970s.

The DPD lists 50,960 human drug products, with dates from 1904 to October 2026. After removing homeopathic products and products with no ATC code, 44,177 remain; 24,462 of them are prescription drugs.

Terms such as DIN, drug line, ATC code and HHI are defined in [Key terms](docs/methodology.md#key-terms). Grouping rules and the database layout are in [docs/methodology.md](docs/methodology.md).

## Results

Health Canada gives each strength and form of a drug its own DIN, so a company selling sertraline in 25, 50 and 100 mg tablets holds three DINs. The results below count both DINs and drug lines. A drug line is one company's products with the same ATC code, so those three sertraline DINs are one line. The 24,462 prescription DINs make up 9,555 drug lines, an average of 2.6 DINs per line.

### Companies

Generic manufacturers hold the most prescription drugs. Apotex has the most drug lines (429, from 1,270 prescription DINs), followed by Pharmascience (381), Teva Canada (371), Sandoz Canada (352) and Jamp Pharma (294). Teva Canada has the most prescription DINs (1,372) because it files more strengths per drug (3.7 DINs per line against Apotex's 3.0). Pfizer Canada, with 194 lines, is the only brand-name company in the top ten.

![Top companies](docs/images/top_companies_rx.png)

The company with the most new prescription drug lines has changed over time: Sandoz Canada in 2000-04, Teva Canada in 2005-09, Sanis Health in 2010-14, Apotex in 2015-19 and Jamp Pharma in 2020-24. The top ten companies held 36% of new lines in 1995-99 (1,298 new lines in that period), 48% in 2005-09 (870 lines) and 41% in 2020-24 (1,186 lines). The Herfindahl-Hirschman index for those periods is 193, 297 and 276.

### Therapeutic areas

Counting all DINs, dermatologicals are the largest ATC group (9,509 products, 21.5%), but 8,855 of those are non-prescription items such as sunscreens and skin creams; Procter & Gamble, Avon and Johnson & Johnson hold the most. Among prescription DINs, nervous system drugs lead with 6,643 (27.2%), followed by cardiovascular drugs (4,592, 18.8%), anti-infectives (2,653, 10.8%) and cancer and immune drugs (2,206, 9.0%).

![Therapeutic areas](docs/images/therapeutic_areas_rx.png)

### Psychiatric drugs

The DPD has 3,895 psychiatric DINs (ATC N05 and N06). Counted as DINs, psychiatric drugs made up 15% of new prescription products in 1995-2004 (448 of 2,983 in 1995-99 and 285 of 1,874 in 2000-04), 21% in 2005-09 (553 of 2,634) and 12% in 2020-24 (402 of 3,287). Most of the 2005-09 peak is extra strengths: generic risperidone, quetiapine and olanzapine added 254 DINs in those five years (`sql/15_psych_generic_waves.sql`). Counted as drug lines, the psychiatric share held at 12% to 14% from 1995 to 2009 and then fell to 7% in 2020-24 (87 of 1,186 new lines).

![Psychiatric share](docs/images/psych_share_rx.png)

The mix within psychiatric drug lines changed in four ways. Anxiolytics, mostly benzodiazepines, were 17% to 38% of new psychiatric lines from 1965 to 1999 (before 1996, surviving products only). Since 2005 they have been under 7%. Antidepressants have been the largest class in every period since 1990, peaking at 56% of new lines in 2000-04, when generic paroxetine, sertraline and citalopram arrived. Antipsychotics jumped from 5% of new lines in 2000-04 to 36% in 2005-09, as generic risperidone, olanzapine and quetiapine arrived. ADHD drugs were 5% to 6% of new lines from 1990 to 2014, 12% in 2015-19 and 21% in 2020-24. Lisdexamfetamine (Vyvanse and its generics) accounted for 67 of the 115 new ADHD DINs in 2020-24 (`sql/15_psych_generic_waves.sql`). Of the 368 ADHD DINs ever listed, 219 are on the market today.

![Psychiatric class mix](docs/images/psych_class_mix.png)

New psychiatric substances have slowed. Canada saw 25 new psychiatric substances in the 1990s (including sertraline, risperidone, olanzapine and quetiapine), 18 in the 2000s, 8 in the 2010s and 9 so far in the 2020s. Recent ones include esketamine (2020), the orexin-blocking sleep drugs lemborexant (2020) and daridorexant (2023), zuranolone (2025), and the Alzheimer's antibodies lecanemab (2025) and donanemab (2026). The most copied psychiatric drugs are olanzapine (278 DINs from 33 companies), quetiapine (236 from 33) and risperidone (230 from 29).

Ketamine and esketamine appear in 14 human products (`sql/14_esketamine_ketamine.sql`). Spravato, Janssen's esketamine nasal spray, is the only esketamine product; its first DPD status date is May 2020, and it is marketed today. The other 13 are ketamine injections from 5 companies, starting with Ketalar in 1972: 7 are marketed, 3 approved but not yet sold and 3 cancelled. Ketamine's ATC code is N01AX03 (anaesthetics), so it is not counted among the psychiatric drugs above.

### Overlapping counts

Counts overlap and must not be added up. Psychiatric drugs sit inside the nervous system group (N), and a company is counted in every therapeutic area where it holds products. DIN counts and drug line counts describe the same products, so they cannot be added together either.

## Power BI report

The Power BI report (`dashboard/canadian-drug-products-db.pbix`, also exported as [a PDF](dashboard/canadian-drug-products-db.pdf)) has four pages built from the CSVs in `powerbi/`.

![Power BI: companies](docs/images/powerbi_companies.png)

The Companies page ranks the top 10 companies by prescription drug lines, with a dropdown to limit it to one five-year period.

![Power BI: therapeutic areas](docs/images/powerbi_therapeutic_areas.png)

The Therapeutic areas page shows new drug lines by area and five-year period as a heatmap, above total prescription products by area.

![Power BI: psychiatric drugs](docs/images/powerbi_psychiatric_drugs.png)

The Psychiatric drugs page shows the psychiatric share of new prescription drug lines and the mix of classes from 1970 on.

![Power BI: ketamine and esketamine](docs/images/powerbi_ketamine.png)

The last page lists the 14 ketamine and esketamine products.

## Limitations

The counts are DINs and drug lines. They do not measure sales or use.

Most dates before mid-1996 are year-only, and the DPD records almost no cancellations before 1996. Products withdrawn before mid-1996 are therefore missing, so results for earlier periods describe products still sold in 1996. The charts shade these periods.

Companies are grouped by name. Mergers are not combined, and each product shows its current or last DIN owner.

Psychiatric drugs are those with ATC code N05 or N06 only. Drugs used in psychiatry under other codes, such as clonidine for ADHD (C02) and naltrexone for alcohol use disorder (N07), are not counted.

The last period, 2025-26, covers about 22 months.

## Data

Health Canada, Drug Product Database data extracts, downloaded in October 2026 from https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database/what-data-extract-drug-product-database.html. Four zip files, one per product status: marketed (`allfiles.zip`), approved but not yet marketed (`allfiles_ap.zip`), cancelled or inactive (`allfiles_ia.zip`) and dormant (`allfiles_dr.zip`). Each zip holds the same set of related files linked by `drug_code`: products, companies, active ingredients, status history, therapeutic class (ATC), dosage form, route, schedule, packaging, veterinary species and biosimilar flags.

Contains information licensed under the Open Government Licence – Canada.

The code is licensed under the MIT License (see `LICENSE`). Each data source keeps its own licence and terms; for the DPD, that is the Open Government Licence – Canada above.

## How to reproduce

Use Python 3.11 or later. CI runs Python 3.11. Power BI Desktop opens the report.

From the project folder, in Git Bash, set up a virtual environment and install the pinned packages:

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

In PowerShell, activate with `.venv\Scripts\Activate.ps1` instead.

The four DPD zips are in `data/raw/` and are tracked in Git. To download them again, get the extracts from the Health Canada page in [Data](#data) and save them in `data/raw/` under the same names.

Run the whole pipeline. It rewrites `results/`, `docs/images/` and `powerbi/`:

```bash
./run_all.sh
```

To run the steps one at a time, use:

```bash
python scripts/01_build_database.py   # builds data/dpd.db from data/raw/
python scripts/02_run_queries.py      # writes results/*.csv
python scripts/03_make_charts.py      # writes docs/images/*.png
python scripts/04_export_powerbi.py   # writes powerbi/*.csv
```

If `python` is not Python 3.11 or later, set `PYTHON` to another interpreter, for example `PYTHON=py ./run_all.sh`.

Open `dashboard/canadian-drug-products-db.pbix` in Power BI Desktop. The report reads the CSVs in `powerbi/`. Power BI stores the CSV file paths as absolute paths, so if Power BI cannot find them, point each data source to its file in `powerbi/`. `powerbi/POWERBI_STEPS.md` lists the model, the DAX measures and the pages.

To check the code, run the linter and the tests:

```bash
ruff check .
pytest
```

The tests use small inline data, so they need no network and no raw zips. `tests/make_fake_extracts.py OUT_DIR` writes small random zips in the DPD layout for testing the code without the real files.

## Project layout

- `data/raw/`: the four DPD zip files (input).
- `scripts/01_build_database.py`: loads the zips into `data/dpd.db`, a SQLite database that Git does not track.
- `sql/`: the views in `00_views.sql` and the query files.
- `scripts/02_run_queries.py`: runs the queries and writes `results/`.
- `scripts/03_make_charts.py`: draws the charts in `docs/images/`.
- `scripts/04_export_powerbi.py`: writes the report tables to `powerbi/`.
- `dashboard/`: the Power BI report and its PDF export.
- `docs/methodology.md`: definitions, grouping rules, database layout, query list and key terms.
- `tests/`: pytest tests and the fake-data generator.
