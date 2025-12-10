import sqlite3
import pandas as pd

csv_file = r"C:\Users\Sundhar\realtime-attribution-local\dbt_project\seeds\ga4_events_sample.csv"
db_file = r"C:\Users\Sundhar\realtime-attribution-local\dbt_project\dbt_local.db"

df = pd.read_csv(csv_file)
conn = sqlite3.connect(db_file)
df.to_sql('ga4_events_sample', conn, if_exists='replace', index=False)
conn.close()
print("CSV loaded into SQLite successfully!")