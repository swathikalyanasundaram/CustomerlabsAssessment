-- Attribution model: First-click and Last-click per user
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
    user_pseudo_id
