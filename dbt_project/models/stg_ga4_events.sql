-- Staging model: clean GA4 events
SELECT
    event_timestamp,
    event_name,
    user_pseudo_id,
    session_id,
    source,
    medium,
    campaign,
    page_location
FROM
    ga4_events_sample
