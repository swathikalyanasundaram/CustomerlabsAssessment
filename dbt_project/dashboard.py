import sqlite3
import pandas as pd
import streamlit as st

# Connect to SQLite
db_file = r"C:\Users\Sundhar\realtime-attribution-local\dbt_project\dbt_local.db"
conn = sqlite3.connect(db_file)

# Load events
df_events = pd.read_sql("SELECT * FROM ga4_events_sample", conn)

# Attribution logic (first & last click)
ranked = df_events.copy()
ranked['first_click_rank'] = ranked.groupby('user_pseudo_id')['event_timestamp'].rank(method='first')
ranked['last_click_rank'] = ranked.groupby('user_pseudo_id')['event_timestamp'].rank(method='first', ascending=False)

first_last_df = ranked.groupby('user_pseudo_id').apply(
    lambda x: pd.Series({
        'first_click_source': x.loc[x.first_click_rank==1, 'source'].values[0],
        'first_click_medium': x.loc[x.first_click_rank==1, 'medium'].values[0],
        'last_click_source': x.loc[x.last_click_rank==1, 'source'].values[0],
        'last_click_medium': x.loc[x.last_click_rank==1, 'medium'].values[0]
    })
).reset_index()

# Streamlit dashboard
st.title("GA4 First-Click / Last-Click Attribution")

st.subheader("First vs Last Click Totals")
st.dataframe(first_last_df)

st.subheader("Channel Breakdown")
st.bar_chart(first_last_df[['first_click_source', 'last_click_source']].apply(pd.Series.value_counts).fillna(0))

st.subheader("All Events (Live Panel)")
st.dataframe(df_events)

conn.close()
