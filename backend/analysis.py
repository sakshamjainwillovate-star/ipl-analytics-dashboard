import pandas as pd

def load_data():
    df = pd.read_csv("data/ball_by_ball_ipl.csv")
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    return df

# 🔥 Basic Stats
def get_basic_stats():
    df = load_data()

    total_matches = df['match_id'].nunique()
    total_runs = df['runs_from_ball'].sum()

    most_runs_team = df.groupby('bat_first')['runs_from_ball'].sum().idxmax()
    top_batsman = df.groupby('batter')['runs_from_ball'].sum().idxmax()

    return {
        "total_matches": int(total_matches),
        "total_runs": int(total_runs),
        "top_team": most_runs_team,
        "top_batsman": top_batsman
    }

# 📊 Runs per Team (for chart)
def runs_per_team(team=None):
    df = load_data()

    if team:
        df = df[df['bat_first'] == team]

    team_runs = df.groupby('bat_first')['runs_from_ball'].sum().reset_index()

    return team_runs.to_dict(orient='records')

def get_teams():
    df = load_data()
    teams = df['bat_first'].dropna().unique().tolist()
    return teams