import streamlit as st
import pandas as pd

st.set_page_config(page_title="IPL Analytics Dashboard", layout="wide")

st.title("🏏 IPL Analytics Dashboard")
st.markdown("### Full IPL Historical Analysis (2008–Present)")

@st.cache_data
def load_data():
    url = "https://drive.google.com/uc?id=1uaOW4AvJehg6MHq44OiTeOfLEvRthPS7"
    df = pd.read_csv(url, low_memory=False)
    df = df[df["ball"].notna()]
    return df

df = load_data()

# Sidebar filter
st.sidebar.header("Filters")
teams = sorted(df["batting_team"].unique())
selected_team = st.sidebar.selectbox("Select Team", teams)

team_df = df[df["batting_team"] == selected_team]

# --- TEAM METRICS ---
st.subheader(f"📊 Team Overview — {selected_team}")

col1, col2, col3 = st.columns(3)
col1.metric("Matches Played", team_df["match_id"].nunique())
col2.metric("Total Runs", int(team_df["runs_off_bat"].sum()))
col3.metric("Total Sixes", int((team_df["runs_off_bat"] == 6).sum()))

# Top players in team
st.subheader("Top 10 Run Scorers (Team)")
top_players = (
    team_df.groupby("striker")["runs_off_bat"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
st.dataframe(top_players)

st.divider()

# --- TEAM COMPARISON ---
st.subheader("🏏 All Team Total Runs Comparison")
team_runs = (
    df.groupby("batting_team")["runs_off_bat"]
    .sum()
    .sort_values(ascending=False)
)
st.bar_chart(team_runs)

st.divider()

# --- ORANGE CAP ---
st.subheader("🏆 Orange Cap Leaders (All-Time)")
orange_cap = (
    df.groupby("striker")["runs_off_bat"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
st.dataframe(orange_cap)

# --- PURPLE CAP ---
st.subheader("🎯 Purple Cap Leaders (All-Time)")
wickets_df = df[df["wicket_type"].notna()]
purple_cap = (
    wickets_df.groupby("bowler")["wicket_type"]
    .count()
    .sort_values(ascending=False)
    .head(10)
)
st.dataframe(purple_cap)

# --- STRIKE RATE ---
st.subheader("⚡ Best Strike Rate (Min 500 Runs)")
player_runs = df.groupby("striker")["runs_off_bat"].sum()
player_balls = df.groupby("striker")["ball"].count()
strike_rate = ((player_runs / player_balls) * 100)
strike_rate = strike_rate[player_runs > 500].sort_values(ascending=False).head(10)
st.dataframe(strike_rate)

# --- ECONOMY ---
st.subheader("💰 Best Economy (Min 300 Balls)")
bowler_runs = df.groupby("bowler")["runs_off_bat"].sum()
bowler_balls = df.groupby("bowler")["ball"].count()
economy = (bowler_runs / (bowler_balls / 6))
economy = economy[bowler_balls > 300].sort_values().head(10)
st.dataframe(economy)
