#Display the game title 

game_title = "Snakes and Ladders"
print(game_title)
print("Two players race to square 100")

#ask the input from the both player
first_player_name = input("Enter the First Player : ")
second_player_name = input("Enter the Second Player : ")

#to display the both player names
print("First Player : ",first_player_name)
print("Second Player : ",second_player_name)

print("Matchup : ",first_player_name," VS ",second_player_name)

print("Starting position")

#initalize the player positon and die value as 0
player_position = 0
computer_position = 0
GOAL_SQUARE = 100

print(first_player_name," : ",player_position)
print(second_player_name," : ",computer_position)

print("Goal square: ",GOAL_SQUARE)

active_player = first_player_name

print("Next turn : ",active_player)

#ask the die value and store it one player_die_value
player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))

print(first_player_name," enters : ",player_position," -> ",player_die_value)
print("Position : ",first_player_name," , ",player_die_value, " ",second_player_name," ",computer_position)
player_position += player_die_value

computer_die_value = int(input(f"Enter {second_player_name}'s die [1-6]: "))

print(second_player_name," enters : ",computer_position," -> ",computer_die_value)
print("Position : ",first_player_name," , ",player_die_value, " ",second_player_name," ",computer_die_value)
computer_position += computer_die_value