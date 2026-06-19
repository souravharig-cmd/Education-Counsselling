"""
Starter training script for the rank-to-college prediction model.
Run this after parse_josaa_pdf.py has produced a clean combined CSV
of historical cutoffs in ../data/processed/
"""

import pandas as pd

DATA_PATH = "../data/processed/josaa_combined.csv"
MODEL_OUTPUT = "models/rank_predictor_v1.pkl"


def load_data(path):
    return pd.read_csv(path)


def main():
    print("Loading data...")
    df = load_data(DATA_PATH)
    print(f"Loaded {len(df)} rows")

    # TODO: Feature engineering - encode institute, branch, category as numeric
    # TODO: Train XGBoost/LightGBM model with closing_rank as target
    # TODO: Save trained model: joblib.dump(model, MODEL_OUTPUT)

    print("Training pipeline placeholder - fill in once real data is ready")


if __name__ == "__main__":
    main()
