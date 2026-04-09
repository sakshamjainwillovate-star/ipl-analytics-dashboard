from flask import Flask, jsonify, request
from flask_cors import CORS
from analysis import get_basic_stats, runs_per_team, get_teams

app = Flask(__name__)
CORS(app)

# 🔥 Basic stats API
@app.route('/api/stats', methods=['GET'])
def stats():
    return jsonify(get_basic_stats())

# 📊 Runs per team API (with filter)
@app.route('/api/team-runs', methods=['GET'])
def team_runs():
    team = request.args.get('team')
    return jsonify(runs_per_team(team))

# 🆕 🔥 NEW: ALL TEAMS RUNS API (IMPORTANT FIX)
@app.route('/api/all-teams-runs', methods=['GET'])
def all_teams_runs():
    return jsonify(runs_per_team(None))  # 👈 THIS IS THE KEY

# 🏏 Get all teams (for dropdown)
@app.route('/api/teams', methods=['GET'])
def teams():
    return jsonify(get_teams())

# 🚀 Run server
if __name__ == '__main__':
    app.run(debug=True)