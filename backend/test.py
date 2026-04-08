from analysis import get_basic_stats

print("🚀 Running IPL Analytics...\n")

stats = get_basic_stats()

print("🔥 IPL Analytics Results:\n")

print(f"📊 Total Matches: {stats['total_matches']}")
print(f"🏏 Total Runs: {stats['total_runs']}")
print(f"🏆 Top Team: {stats['top_team']}")
print(f"👑 Top Batsman: {stats['top_batsman']}")