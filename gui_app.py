"""Desktop GUI launcher for Financial Data Quality Checker."""

from finforensic_core.gui import launch
from finforensic_data_quality.quality import analyze

if __name__ == "__main__":
    launch("Financial Data Quality Checker", analyze, db_path="finforensic-data-quality-cases.db")
