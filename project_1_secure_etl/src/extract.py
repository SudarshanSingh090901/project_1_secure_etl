import pandas as pd
import logging

def extract_data():
    logging.info("Extracting data from Excel file")

    df = pd.read_csv("employees.csv")


    logging.info(f"Records extracted: {len(df)}")
    return df
