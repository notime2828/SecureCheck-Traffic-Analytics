
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("securecheck.db")


def run_query(title, query):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    result = pd.read_sql_query(query, connection)
    print(result.to_string(index=False))


# =====================================
# 1. OVERALL TRAFFIC STOP SUMMARY
# =====================================

run_query(
    "1. OVERALL TRAFFIC STOP SUMMARY",
    """
    SELECT
        COUNT(*) AS total_stops,
        SUM(is_arrested) AS total_arrests,
        SUM(search_conducted) AS total_searches,
        SUM(drugs_related_stop) AS drug_related_stops
    FROM traffic_stops;
    """
)


# =====================================
# 2. STOPS BY VIOLATION
# =====================================

run_query(
    "2. TRAFFIC STOPS BY VIOLATION",
    """
    SELECT
        violation,
        COUNT(*) AS total_stops
    FROM traffic_stops
    GROUP BY violation
    ORDER BY total_stops DESC;
    """
)


# =====================================
# 3. TRAFFIC STOPS BY HOUR
# =====================================

run_query(
    "3. TRAFFIC STOPS BY HOUR",
    """
    SELECT
        stop_hour,
        COUNT(*) AS total_stops
    FROM traffic_stops
    GROUP BY stop_hour
    ORDER BY stop_hour;
    """
)


# =====================================
# 4. SEARCH STATUS DISTRIBUTION
# =====================================

run_query(
    "4. SEARCH STATUS DISTRIBUTION",
    """
    SELECT
        search_status,
        COUNT(*) AS total_records
    FROM traffic_stops
    GROUP BY search_status
    ORDER BY total_records DESC;
    """
)


# =====================================
# 5. ARRESTS BY VIOLATION
# =====================================

run_query(
    "5. ARRESTS BY VIOLATION",
    """
    SELECT
        violation,
        COUNT(*) AS total_stops,
        SUM(is_arrested) AS total_arrests,
        ROUND(
            100.0 * SUM(is_arrested) / COUNT(*), 2
        ) AS arrest_percentage
    FROM traffic_stops
    GROUP BY violation
    ORDER BY arrest_percentage DESC;
    """
)


# =====================================
# 6. DRUG-RELATED STOPS BY HOUR
# =====================================

run_query(
    "6. DRUG-RELATED STOPS BY HOUR",
    """
    SELECT
        stop_hour,
        COUNT(*) AS drug_related_stops
    FROM traffic_stops
    WHERE drugs_related_stop = 1
    GROUP BY stop_hour
    ORDER BY drug_related_stops DESC;
    """
)


# =====================================
# 7. DRIVER AGE GROUP ANALYSIS
# =====================================

run_query(
    "7. DRIVER AGE GROUP ANALYSIS",
    """
    SELECT
        CASE
            WHEN driver_age < 18 THEN 'Under 18'
            WHEN driver_age BETWEEN 18 AND 25 THEN '18-25'
            WHEN driver_age BETWEEN 26 AND 40 THEN '26-40'
            WHEN driver_age BETWEEN 41 AND 60 THEN '41-60'
            WHEN driver_age > 60 THEN 'Above 60'
            ELSE 'Unknown'
        END AS age_group,
        COUNT(*) AS total_stops,
        SUM(is_arrested) AS total_arrests
    FROM traffic_stops
    GROUP BY age_group
    ORDER BY total_stops DESC;
    """
)


# Close connection
connection.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")
