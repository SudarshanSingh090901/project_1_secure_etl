import sqlite3
import logging

def load_data(df):

    logging.info("Loading data into Sqlite database")

    conn = sqlite3.connect("company.db")

    df.to_sql("employees_clean", conn, if_exists="replace", index=False)


    logging.info("Load completed successfully")