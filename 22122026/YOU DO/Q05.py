
from tournament.scoring import points
from tournament.rankings import rank_teams

team_count = int(input("Number of teams: "))
team_points = []

for _ in range(team_count):
    name = input("Team name: ")
    wins = int(input("Wins: "))
    draws = int(input("Draws: "))
    team_points.append((name, points(wins, draws)))

ranked = rank_teams(team_points)
print(", ".join(f"{name}: {total}" for name, total in ranked))
