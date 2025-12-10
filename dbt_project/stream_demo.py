import sqlite3
from datetime import datetime
import random

# SQLite database
db_file = r"C:\Users\Sundhar\realtime-attribution-local\dbt_project\dbt_local.db"
conn = sqlite3.connect(db_file)
cur = conn.cursor()

# Sample data for streaming
sample_users = ["USER100", "USER101", "USER102"]
sample_sources = ["google", "facebook", "organic"]
sample_mediums = ["cpc", "paid", "search"]
sample_campaigns = ["holiday_sale", "summer_sale", "spring_launch"]
sample_pages = ["https://example.com/home", "https://example.com/product", "https://example.com/checkout"]

# Stream 5–20 events
num_events = random.randint(5, 20)
for _ in range(num_events):
    event_timestamp = datetime.utcnow().isoformat()
    event_name = random.choice(["page_view", "session_start", "purchase"])
    user_id = random.choice(sample_users)
    session_id = random.randint(100, 500)
    source = random.choice(sample_sources)
    medium = random.choice(sample_mediums)
    campaign = random.choice(sample_campaigns)
    page_location = random.choice(sample_pages)

    cur.execute("""
    INSERT INTO ga4_events_sample
    (event_timestamp, event_name, user_pseudo_id, session_id, source, medium, campaign, page_location)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (event_timestamp, event_name, user_id, session_id, source, medium, campaign, page_location))

conn.commit()
conn.close()

print(f"{num_events} new events streamed successfully!")
