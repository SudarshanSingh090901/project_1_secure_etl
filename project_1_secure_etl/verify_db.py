import sqlite3
import pandas as pd

conn = sqlite3.connect("company.db")
df = pd.read_sql("SELECT * FROM employees_clean", conn)

print(df)