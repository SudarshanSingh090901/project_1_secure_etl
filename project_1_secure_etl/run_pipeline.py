import logging
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def main():

    logging.info("Pipeline started")

    df = extract_data()
    df = transform_data(df)
    load_data(df)

    logging.info("Pipeline finished successfully")

if __name__ == "__main__":
    main()
