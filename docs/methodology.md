# Methodology

This file holds the definitions, grouping rules, database layout and query list for the project. The [README](../README.md) gives the results.

## Definitions

A product is one DPD record (one drug identification number, or DIN). The same drug sold by ten companies in three strengths counts as thirty DINs. A drug line is one company's products with the same ATC code (view `v_line`), so the same example counts as ten lines. A line's date is the date of its earliest DIN. Neither count measures sales.

The analysis set is human drugs with an ATC code, excluding homeopathic products. Prescription products are those with any schedule other than non-prescription, ethical or homeopathic.

Psychiatric drugs are products with an ATC code in N05 (psycholeptics) or N06 (psychoanaleptics): antipsychotics (N05A), anxiolytics (N05B), hypnotics and sedatives (N05C), antidepressants (N06A), psychostimulants and ADHD drugs (N06B), combinations (N06C) and anti-dementia drugs (N06D). Lithium (N05AN) falls under antipsychotics in this scheme. Drugs used in psychiatry that sit elsewhere in the ATC system are left out, such as clonidine for ADHD (C02) and naltrexone for alcohol use disorder (N07). A substance is an ATC level 5 code, so salt forms of one drug count together.

A product's date is the earliest date in its status history. Most dates before mid-1996 are year-only: they are MARKETED dates recorded as 31 December. 287 products dated before 1996 have an exact date (`02b_date_checks.sql`). From July 1996 on, records have exact dates, and most start with an APPROVED status. `02b_date_checks.sql` looks for a pile-up when the format changed and finds none on a single day: the most products sharing one exact date is 57 (15 August 1997). Yearly counts do peak in 1997, with 1,779 products against 1,335 in 1996 and 1,462 in 1998, spread across every month (`02d_early_history_checks.sql`). That peak raises the 1995-99 counts, so the results compare shares within each period, not raw counts. The DPD records almost no cancellations before 1996: 7 products have a cancellation date before 1996, against 1,710 in 1996 and 3,143 in 1997 (all product classes, `02d_early_history_checks.sql`). Products withdrawn before mid-1996 are therefore missing, and all but 6 of the 11,587 products dated before 1996 were still on the market in 1996. Results for periods before 1996 describe those surviving products, grouped by the year they first went on sale, and undercount the drugs actually approved at the time. The charts shade these periods. The last period, 2025-26, covers about 22 months.

Company names are grouped by removing punctuation and legal-form words (Inc, ULC, Ltd and similar), so "Pfizer Canada Inc." and "PFIZER CANADA ULC" count as one company. Mergers are not combined: Novopharm, which Teva bought and later renamed Teva Canada, still appears separately with 273 prescription products, none marketed today. The company on a record is its current or last DIN owner, so an old brand can appear under the company that owns it now (olanzapine's first product is listed under Cheplapharm, not Eli Lilly).

## Checks

The DPD extracts hold 50,960 human products. None lacks a company or a status date (`results/02_data_checks.csv`). The analysis set has 44,177 products. The others have no ATC code or are homeopathic.

`02c_null_profile.sql` writes the share of NULL values in every column to `results/02c_null_profile.csv`.

## Database

SQLite, built by `scripts/01_build_database.py` with the Python standard library. One table per DPD file type, with an `extract` column saying which zip each row came from. The main tables are `drug` (drug_code, din, brand_name, class), `company` (company_name, country), `ingredient` (ingredient, strength), `status` (status, history_date), `therapeutic_class` (tc_atc_number, tc_atc) and `schedule`. The build also loads `dosage_form`, `route`, `pharm_standard`, `package`, `vet_species`, `biosimilar` and `inactive_product`. Every table joins on `drug_code`.

Lookup tables added by the build: `atc_level1` (WHO ATC main groups), `psych_class` (N05/N06 level 3 classes) and `company_clean` (grouped company names). `sql/00_views.sql` joins the tables into `v_product` (one row per product), `v_human` (human drugs), `v_analysis` (the analysis set), `v_line` (one row per drug line) and `v_drug_lookup` (one row per product with its DIN, ingredients, ATC code, form, route, schedule, company and status, for joining other sources such as adverse event reports to the DPD).

## Queries

- `01_table_counts.sql`: Rows per table and extract.
- `02_data_checks.sql`: Products missing a company, ATC code or date, and the size of the analysis set.
- `02b_date_checks.sql`: Products per first year, year-only dates and the largest same-day count.
- `02c_null_profile.sql`: Share of NULL values in every column of the DPD tables.
- `02d_early_history_checks.sql`: Cancellation dates up to 1997 and 1997 products by month.
- `03_top_companies.sql`: Companies with the most products.
- `03b_top_companies_rx.sql`: Companies with the most prescription drug lines and DINs.
- `04_therapeutic_areas.sql`: Products by ATC main group, prescription and non-prescription.
- `05_area_by_period.sql`: Therapeutic area mix by five-year period.
- `06_top_companies_by_area.sql`: Top five companies in each area.
- `07_concentration_by_period.sql`: Top-10 share and Herfindahl-Hirschman index of new prescription drug lines by period.
- `08_psych_share_by_period.sql`: Psychiatric share of new prescription DINs and drug lines by period.
- `09_psych_mix_by_period.sql`: Psychiatric class mix of DINs and drug lines by period.
- `10_psych_ingredient_entry.sql`: First Canadian product for each psychiatric substance.
- `11_psych_top_companies_by_decade.sql`: Top psychiatric companies by decade.
- `12_psych_status.sql`: Current status of psychiatric products by class.
- `13_psych_new_substances_by_decade.sql`: New psychiatric substances per decade.
- `14_esketamine_ketamine.sql`: Every human ketamine and esketamine product, from the drug lookup view.
- `15_psych_generic_waves.sql`: New DINs for the antipsychotic generics of 2005-09 and lisdexamfetamine in 2020-24.

## Diagrams

![Database schema](images/diagram-erd.svg)

The tables in dpd.db and their keys.

![Data flow](images/diagram-dataflow.svg)

Health Canada DPD extracts to SQLite, SQL results and Power BI.

![SQL files](images/diagram-sql-tree.svg)

The files in sql/. The groups come from the file names.

## Key terms

Analysis set: The products this project analyses: human drugs with an ATC code, excluding homeopathic products (44,177 products).

Anatomical Therapeutic Chemical (ATC) classification: The World Health Organization's system for grouping drugs, with five levels. For sertraline, level 1 is N (nervous system), level 2 is N06 (psychoanaleptics), level 3 is N06A (antidepressants), level 4 is N06AB (selective serotonin reuptake inhibitors) and level 5 is N06AB06 (sertraline itself).

Anti-dementia drugs (N06D): Drugs for Alzheimer's disease and other dementias, such as donepezil, memantine and the antibodies lecanemab and donanemab.

Antidepressants (N06A): Drugs for depression, including selective serotonin reuptake inhibitors (SSRIs) such as fluoxetine, sertraline and citalopram.

Antipsychotics (N05A): Drugs for schizophrenia, bipolar disorder and other psychotic illness, such as haloperidol, risperidone, olanzapine and quetiapine. Lithium is also classed here.

Anxiolytics (N05B): Drugs for anxiety. Most in the DPD are benzodiazepines such as lorazepam, alprazolam and diazepam.

Biosimilar: A biologic drug (made from living cells) shown to be highly similar to a biologic already approved in Canada.

Brand-name drug: The first version of a drug, sold by the company that developed it or now owns it, such as Zoloft for sertraline.

Common table expression (CTE): A named subquery written with WITH at the top of a SQL query. Most queries in `sql/` use CTEs to build their result in steps.

Drug identification number (DIN): The eight-digit number Health Canada gives a drug product before it can be sold. Each combination of company, brand name, active ingredients, strength, dosage form and route gets its own DIN.

Drug line: This project's unit for combining strengths: one company's products with the same ATC code. Three strengths of one company's sertraline are three DINs and one drug line.

Drug Product Database (DPD): Health Canada's public database of drug products approved for sale in Canada, including human, veterinary, disinfectant and radiopharmaceutical products.

Extract: One of the four zip files Health Canada publishes, split by product status: marketed, approved (authorized but not yet sold), dormant (not being sold, but the DIN is kept) and inactive (cancelled).

Generic drug: A copy of a brand-name drug with the same active ingredient, sold once patents and data protection have expired. Health Canada requires the company to show it acts in the body the same way as the brand-name drug.

Herfindahl-Hirschman index (HHI): A measure of how concentrated a market is: the sum of each company's squared percentage share. It runs from near 0 (many small companies) to 10,000 (one company holds everything).

Homeopathic product: A product made from highly diluted substances under homeopathic principles. These are listed in the DPD but mostly lack ATC codes, so this project excludes them.

Hypnotics and sedatives (N05C): Sleep drugs and sedatives, such as zopiclone, zolpidem, midazolam and the orexin receptor blockers lemborexant and daridorexant.

Join: A SQL operation that combines rows from two tables on a shared column. Every DPD table joins on `drug_code`.

Open Government Licence – Canada: The licence Health Canada releases the DPD under. It allows copying, changing and sharing the data with attribution.

Prescription product: In this project, a product with any schedule other than non-prescription, ethical or homeopathic. Ethical products are non-prescription drugs marketed mainly to health professionals.

Psychiatric drugs: In this project, products with an ATC code in N05 (psycholeptics, which calm or sedate) or N06 (psychoanaleptics, which stimulate or lift mood).

Psychostimulants and ADHD drugs (N06B): Drugs mainly for attention deficit hyperactivity disorder, such as methylphenidate, lisdexamfetamine and atomoxetine, plus drugs for wakefulness such as modafinil.

Schedule: The legal category a drug is sold under, such as prescription, non-prescription, or controlled substances under the Controlled Drugs and Substances Act.

Status history: The DPD's record of each status change for a product (approved, marketed, dormant, cancelled) with its date. This project dates each product by its earliest status.

Substance: An ATC level 5 code. Different salt forms of one drug (for example, two forms of paroxetine) count as one substance.

Survivorship bias: Distortion that comes from looking only at items that lasted. The DPD has almost no products cancelled before 1996, so earlier periods show only drugs still sold in 1996.

Therapeutic area: In this project, an ATC level 1 group, such as nervous system or cardiovascular system.

View: A saved SQL query that behaves like a table. `v_product`, `v_human`, `v_analysis`, `v_line` and `v_drug_lookup` are views.

Window function: A SQL function that calculates across a set of related rows without collapsing them, such as ROW_NUMBER() for ranking or SUM() OVER (PARTITION BY ...) for shares within a group.
