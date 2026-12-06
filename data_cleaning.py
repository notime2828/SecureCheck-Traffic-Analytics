
import pandas as pd
import numpy as np

# =====================================
# 1. LOAD DATA
# =====================================

df = pd.read_csv("Traffic_stops.csv", low_memory=False)

print("Original dataset:", df.shape)


# =====================================
# 2. STANDARDIZE COLUMN VALUES
# =====================================

df.columns = df.columns.str.strip()

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].str.strip()

# Convert empty text values into missing values
df = df.replace(r"^\s*$", np.nan, regex=True)


# =====================================
# 3. HANDLE DATE AND TIME
# =====================================

parsed_date = pd.to_datetime(
    df["stop_date"],
    format="%d-%m-%Y",
    errors="coerce"
)

parsed_time = pd.to_datetime(
    df["stop_time"],
    format="%H:%M:%S",
    errors="coerce"
)

# Store dates in standard ISO format
df["stop_date"] = parsed_date.dt.strftime("%Y-%m-%d")

# Create an hour column for time-based analysis
df["stop_hour"] = parsed_time.dt.hour


# =====================================
# 4. CLASSIFY SEARCH RECORDS
# =====================================

conditions = [
    (df["search_conducted"] == False) & df["search_type"].isnull(),

    (df["search_conducted"] == False) & df["search_type"].notnull(),

    (df["search_conducted"] == True) & df["search_type"].isnull(),

    (df["search_conducted"] == True) & df["search_type"].notnull()
]

choices = [
    "No Search",
    "No Search - Type Recorded",
    "Search Type Not Recorded",
    "Search Type Available"
]

df["search_status"] = np.select(
    conditions,
    choices,
    default="Review"
)


# =====================================
# 5. DATA QUALITY CHECKS
# =====================================

# Flag suspicious driver ages without deleting records
df["invalid_driver_age"] = (
    (df["driver_age"] < 0) |
    (df["driver_age"] > 100)
)

# Flag exact duplicate records without deleting them
df["duplicate_record"] = df.duplicated(keep=False)

# Report missing values
print("\nMissing values:")
print(df.isnull().sum())

# Report invalid dates and times
print("\nInvalid dates:", parsed_date.isnull().sum())
print("Invalid times:", parsed_time.isnull().sum())

# Report suspicious ages
print("Suspicious driver ages:", df["invalid_driver_age"].sum())

# Report duplicate records
print("Duplicate records:", df["duplicate_record"].sum())


# =====================================
# 6. SEARCH STATUS SUMMARY
# =====================================

print("\nSearch status distribution:")
print(df["search_status"].value_counts())


# =====================================
# 7. SAVE CLEANED DATASET
# =====================================

df.to_csv("cleaned_traffic_stops.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Final dataset shape:", df.shape)
