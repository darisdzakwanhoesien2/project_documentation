import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from tqdm import tqdm

# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="NYT Popularity — Time Analysis",
    layout="wide"
)

st.title("📰 NYT Tweet Popularity — Time-Based Analysis")

# -------------------------------------------------
# Data Loading
# -------------------------------------------------
DATA_PATH = "data/nytpopular.csv"

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df

try:
    df = load_data(DATA_PATH)
except Exception as e:
    st.error(f"Failed to load data: {e}")
    st.stop()

st.success(f"Loaded {len(df):,} rows")

# -------------------------------------------------
# Show Raw Data (Optional)
# -------------------------------------------------
with st.expander("🔍 Preview raw data"):
    st.dataframe(df.head(50), use_container_width=True)

# -------------------------------------------------
# Time Range Selection
# -------------------------------------------------
st.subheader("⏱ Time Range Selection")

min_time = df["date"].min()
max_time = df["date"].max()

st.caption(f"Data available from **{min_time}** to **{max_time}**")

start_time, end_time = st.slider(
    "Select time range",
    min_value=min_time.to_pydatetime(),
    max_value=max_time.to_pydatetime(),
    value=(min_time.to_pydatetime(), max_time.to_pydatetime()),
    format="YYYY-MM-DD HH:mm"
)

# -------------------------------------------------
# Resampling Interval
# -------------------------------------------------
time_interval = st.selectbox(
    "Resampling interval",
    options=["1H", "6H", "12H", "1D", "7D"],
    index=3
)

# -------------------------------------------------
# Filter Data
# -------------------------------------------------
filtered_df = df[
    (df["date"] >= pd.Timestamp(start_time, tz="UTC")) &
    (df["date"] <= pd.Timestamp(end_time, tz="UTC"))
]

st.info(f"Filtered rows: {len(filtered_df):,}")

# -------------------------------------------------
# Resample Tweet Counts
# -------------------------------------------------
resampled = (
    filtered_df
    .set_index("date")
    .resample(time_interval)
    .count()["id"]
    .rename("tweet_count")
    .reset_index()
)

st.success(f"Total tweets in range: {resampled['tweet_count'].sum():,}")

# -------------------------------------------------
# Plot
# -------------------------------------------------
st.subheader("📊 Tweet Frequency Over Time")

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(
    resampled["date"],
    resampled["tweet_count"],
    width=0.8,
    edgecolor="black"
)

ax.set_title(f"Tweet Frequency ({time_interval} intervals)")
ax.set_xlabel("Time")
ax.set_ylabel("Number of Tweets")
ax.grid(True, linestyle="--", alpha=0.4)
plt.xticks(rotation=45)

st.pyplot(fig)

# -------------------------------------------------
# Show Tables
# -------------------------------------------------
with st.expander("📋 Resampled table"):
    st.dataframe(resampled, use_container_width=True)

with st.expander("ℹ️ DataFrame info"):
    st.text(df.info())
