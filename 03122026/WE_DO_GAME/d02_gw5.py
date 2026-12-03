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

#initalize the player positon and die value as 0
player_position = 0
player_die_value = 0

#ask the die value and store it one player_die_value
player_die_value = int(input("Enter player die [1-6]: "))
print("Player roll : ",player_die_value)

#similary for the computer
computer_die_value = int(input("Enter computer die [1-6]: "))
print("Computer roll : ",computer_die_value)


#display the current status of both players
print("Setup and rolls")
print("First Player : ",first_player_name)
print("Second Player : ",second_player_name)
print("Player roll : ",player_die_value)
print("Computer roll : ",computer_die_value)
