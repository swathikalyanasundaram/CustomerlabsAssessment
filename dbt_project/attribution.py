import sqlite3
import pandas as pd

# Path to your SQLite database
db_file = r"C:\Users\Sundhar\realtime-attribution-local\dbt_project\dbt_local.db"

# Connect to SQLite
conn = sqlite3.connect(db_file)

# SQL logic for first-click and last-click attribution
sql = """
WITH ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER(PARTITION BY user_pseudo_id ORDER BY event_timestamp ASC) AS first_click_rank,
        ROW_NUMBER() OVER(PARTITION BY user_pseudo_id ORDER BY event_timestamp DESC) AS last_click_rank
    FROM
        ga4_events_sample
)
SELECT
    user_pseudo_id,
    MIN(CASE WHEN first_click_rank = 1 THEN source END) AS first_click_source,
    MIN(CASE WHEN first_click_rank = 1 THEN medium END) AS first_click_medium,
    MIN(CASE WHEN last_click_rank = 1 THEN source END) AS last_click_source,
    MIN(CASE WHEN last_click_rank = 1 THEN medium END) AS last_click_medium
FROM
    ranked
GROUP BY
    user_pseudo_id;
"""

# Execute SQL and load results into pandas
df = pd.read_sql(sql, conn)
conn.close()

# Display attribution results
print("=== First-Click / Last-Click Attribution ===")
print(df)
