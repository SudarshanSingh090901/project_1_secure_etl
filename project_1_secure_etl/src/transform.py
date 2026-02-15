import logging
from src.compliance import apply_dpdpa_masking

def transform_data(df):

    logging.info("Starting transformation")

    # Fill missing age
    df["age"] = df["age"].fillna(df["age"].mean())

    # Salary increment example
    df["updated_salary"] = df["salary"] * 1.10

    # Apply compliance rule
    df = apply_dpdpa_masking(df)

    logging.info("Transformation completed")
    return df
