# Rice Production Indonesia 2018–2023: Where Should the Government Act to Protect Rice Supply?

| | |
|---|---|
| **Name** | Javier |
| **NIM** | 2802482641 |
| **Class** | LA18 |
| **Course** | Enterprise Analytics (ISYS6933003) — UAS Take-Home Project |
| **Repository** | https://github.com/javierdnl88/uas-2802482641-rice-production |

## Case summary
I act as a business analyst for **Badan Pangan Nasional (Bapanas)**, supporting the Deputy for Food Availability and Stabilization. Indonesia's paddy production fell from 59.2 million tons (2018) to 54.0 million tons (2023) as harvested area shrank by 1.2 million hectares, and the agency must decide where to spend a limited productivity budget and which provinces need buffer-stock attention. Using provincial harvested area, production and climate data for 34 provinces (2018–2023), I describe what drove the decline, forecast 2024 production per province with a Random Forest model (validated against the real BPS 2024 figures), and recommend a budget allocation using linear programming plus a supply watch-list based on what-if scenarios.

## Dataset
| Source | Use | URL | License / terms |
|---|---|---|---|
| *Data Tanaman Padi Indonesia 2018–2023* (IEEE DataPort). Province, year, harvested area, production (from BPS), rainfall, humidity, temperature (from BMKG); 204 rows × 7 columns | Main dataset | https://ieee-dataport.org/documents/datatanamanpadiindonesia2018-2023 | IEEE DataPort open-access dataset — **license as stated on the dataset page: Creative Commons Attribution 4.0 (CC BY 4.0)**. Author: Erlin Erlin (2024), DOI [10.21227/xqkt-z292](https://doi.org/10.21227/xqkt-z292) |
| BPS table 1498 *Luas Panen, Produksi, dan Produktivitas Padi Menurut Provinsi*, 2018–2024 | Second source, joined on province + year to correct the production column and to validate the 2024 forecast | https://www.bps.go.id/id/statistics-table/2/MTQ5OCMy/luas-panen--produksi--dan-produktivitas-padi-menurut-provinsi.html | Public BPS statistics; free to use with attribution to Badan Pusat Statistik |

Raw files are in `data/raw/` (both are small, so the full data is included):
* `Data_Tanaman_Padi_Indonesia_2018-2023.csv` — the IEEE DataPort file (unchanged).
* `bps_luas_panen_produksi_padi_provinsi_2018_2024.csv` — the BPS table, copied from the BPS website (one row per province and year, 2018–2024, 38 provinces + national total).

**Important data-quality note.** The IEEE file contains wrong production values for 37 province-years in Kalimantan and Sulawesi (implied productivity from 0.12 to 110 t/ha) and a placeholder rainfall value for 2023 (2,555 mm for every province). Both problems are documented and fixed in Step 3 of the notebook.

## Key questions
| # | Type | Question |
|---|---|---|
| KQ1 | Descriptive | How did national production, harvested area and productivity change from 2018 to 2023, and which provinces drive national supply? |
| KQ2 | Descriptive | Which provinces lost the most production between 2018 and 2023, and how is productivity related to climate? |
| KQ3 | Predictive | How much paddy will each province produce in 2024, given its expected harvested area, past productivity and climate? |
| KQ4 | Prescriptive | Given a fixed program budget, how should productivity support be allocated across provinces to maximise additional production, and how much production is at risk in a bad season? |

## Dashboard
* **HTML file:** [`dashboard/dashboard.html`](dashboard/dashboard.html). Download the repository (or just this file) and open it in any browser. It needs no login and no internet (plotly.js is embedded).
* **Public link (GitHub Pages):** https://javierdnl88.github.io/uas-2802482641-rice-production/dashboard/dashboard.html (works after enabling Pages: Settings → Pages → Deploy from branch `main`, folder `/ (root)`).
* Screenshots: [`dashboard/screenshots/`](dashboard/screenshots/)

## Repository structure
```
uas-2802482641-rice-production/
├── README.md
├── report/
│   ├── Report_2802482641_Javier.pdf
│   └── Report_2802482641_Javier.docx
├── notebook/
│   ├── 2802482641_analysis.ipynb
│   └── figures/                          (charts exported by the notebook)
├── dashboard/
│   ├── dashboard.html
│   └── screenshots/
├── data/
│   ├── raw/                              (source files, unchanged)
│   └── processed/                        (clean CSV, SQLite rice.db, model outputs)
├── pipeline/
│   ├── data_pipeline.png                 (pipeline diagram)
│   ├── run_pipeline.py                   (scheduled refresh job)
│   ├── dashboard_template.html           (HTML template filled by the notebook)
│   └── plotly.min.js                     (plotly.js embedded into the dashboard)
└── requirements.txt
```

## How to run the notebook
1. Install Python 3.13 (the version used; 3.11+ should also work) and the libraries: `pip install -r requirements.txt` (add `pip install notebook` or use VS Code / JupyterLab to open the notebook).
2. Open `notebook/2802482641_analysis.ipynb` **from the `notebook/` folder** (all paths are relative, e.g. `../data/raw/...`).
3. Run **Kernel → Restart & Run All**. The run takes under a minute. The random seed is fixed (`SEED = 42`).
4. Outputs: `data/processed/*` (clean data, SQLite database, forecast and allocation), `notebook/figures/*`, `pipeline/data_pipeline.png` and `dashboard/dashboard.html`.

Alternative (same result, how a scheduled refresh would run it): from the repository root run `python pipeline/run_pipeline.py`.

## Main results
* **KQ1:** production −8.8% (59.20 → 53.98 million t) because harvested area fell −10.2%; productivity rose +1.6%. Java = 55.9% of supply; the top three provinces = 51.7%.
* **KQ2:** Jawa Tengah, Sulawesi Selatan, Jawa Barat, Jawa Timur and Aceh explain 76% of the net loss. Productivity differs mainly by region (Java 56.3 vs Kalimantan 34.7 ku/ha); annual rainfall is a weak signal (Spearman ρ = −0.13).
* **KQ3:** Random Forest test error (2022–2023) wMAPE 2.24% vs 7.80% for the baseline linear regression (naive benchmark 1.81%); 2024 national forecast 52.45 vs actual 53.14 million t (−1.3%).
* **KQ4:** a gap-based allocation of Rp 1 trillion adds ≈108,900 t (5.7× a proportional split, Rp 9.2 million per added ton); 4.51 million t is at risk in a downside season; 6 provinces on the supply watch-list.

## Use of AI tools
I used **Claude (Anthropic)** as an assistant in this project. It was used to: suggest the structure of the business case and key questions; write and debug the Python code for the pipeline, preprocessing, models, linear program and the HTML dashboard; detect the data-quality problems by comparing the IEEE file with the BPS table; and draft and edit the language of the report and this README.

Example prompts:
1. *"Saya pilih yang rice production Indonesia ... kerjakan berdasarkan Exam information, Case description, Project Task (step 1 - 5), Github repository requirement, dan Folder Structure. Untuk step 2 menggunakan Python saja untuk data pipeline. Untuk Step 5, dashboard dalam bentuk HTML saja yang bisa langsung dibuka di browser."*
2. *"Check whether the production values in the dataset are plausible and correct them with an official source if needed."*
3. *"Explain which features drive the Random Forest prediction and why the naive benchmark is so strong."*

What I changed / verified myself: I re-ran the whole notebook from top to bottom (30 code cells, fixed seed 42, no errors) and confirmed that the processed data, figures and dashboard are reproduced exactly; checked the numbers in the report against the notebook output files; checked the dataset license on the IEEE DataPort page (CC BY 4.0); removed Colab-specific code so the notebook runs locally with relative paths; and read through the report and this README. Claude was also used for the final review of the repository against the submission checklist. All data are real (IEEE DataPort and BPS); no synthetic data were used, and every number in the report is produced by the notebook. I am responsible for all code, numbers and claims.
