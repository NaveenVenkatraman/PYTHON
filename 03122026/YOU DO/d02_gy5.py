first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

player_die = int(input("Enter player die [1-6]: "))
computer_die = int(input("Enter computer die [1-6]: "))

player_position = 0
computer_position = 0

GOAL_SQUARE = 100

active_side = first_player_name

matchup_line = f"Matchup: {first_player_name} vs {second_player_name}"
print(matchup_line)

print("Starting positions")
print(f"{first_player_name}: {player_position}")
print(f"{second_player_name}: {computer_position}")

print(f"Goal square: {GOAL_SQUARE}")

print(f"Next turn: {active_side} (die {player_die})")

active_side = second_player_name
print(f"Following turn: {active_side} (die {computer_die})")


