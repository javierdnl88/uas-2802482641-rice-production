"""Scheduled refresh job for the rice production pipeline.

Usage (from the repository root):  python pipeline/run_pipeline.py

1. Checks that the raw source files are present in data/raw/.
2. Re-executes notebook/2802482641_analysis.ipynb top to bottom (ingestion -> SQLite storage ->
   preprocessing -> analytics & modeling -> dashboard export) and saves it with outputs.
In a real organization this script is run by a yearly scheduled job (cron / Windows Task Scheduler)
after BPS releases new harvest figures, or manually when BPS revises its data.
"""
from pathlib import Path
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
NOTEBOOK = ROOT / "notebook" / "2802482641_analysis.ipynb"
REQUIRED = ["Data_Tanaman_Padi_Indonesia_2018-2023.csv", "bps_luas_panen_produksi_padi_provinsi_2018_2024.csv"]

missing = [f for f in REQUIRED if not (RAW / f).exists()]
if missing:
    raise SystemExit(f"Missing raw files in {RAW}: {missing}")

nb = nbformat.read(NOTEBOOK, as_version=4)
ExecutePreprocessor(timeout=900, kernel_name="python3").preprocess(nb, {"metadata": {"path": str(NOTEBOOK.parent)}})
nbformat.write(nb, NOTEBOOK)
print("Pipeline finished: notebook re-executed, data/processed and dashboard/dashboard.html refreshed.")
