import logging

def apply_dpdpa_masking(df):
    logging.info("Applying DPDPA masking on name column")

    if "name" in df.columns:
        df["name"] = df["name"].apply(lambda x: str(x)[0] + "***")

    return df
