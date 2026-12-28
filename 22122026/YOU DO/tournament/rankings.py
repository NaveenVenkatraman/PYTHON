def rank_teams(team_points):
    # -points sorts high to low; team name breaks ties A to Z
    return sorted(team_points, key=lambda team: (-team[1], team[0]))
