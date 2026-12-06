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


while(player_position < 100 and computer_position < 100):
    if(active_player == first_player_name):
        print("\n")
        print("Next turn : ",active_player)
        print("****************************")
        #ask the die value and store it one player_die_value
        player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))
        
        if(player_position + player_die_value == 100):
            print("Finish-rule check")
            print(f"{first_player_name} at {player_position} : wins at 100")
            print("Position : ",first_player_name," 100", " | ",second_player_name," ",computer_position)
            
            print("------------------------")
            print("Main game resumes")
            player_position = 7
            computer_position = 7
            continue
            
        
        if(player_position + player_die_value > 100):
            print(f"{first_player_name} at {player_position} : overshoot")
            print("Position : ",first_player_name," ",player_position, " | ",second_player_name," ",computer_position)
            active_player = second_player_name
            continue

        print(first_player_name," enters : ",player_position," -> ",player_die_value)
        player_position += player_die_value
        print("Position : ",first_player_name," ",player_position, " | ",second_player_name," ",computer_position)
       
        active_player = second_player_name
        print("\n")
    else:
        print("\n")
        print("Next turn : ",active_player)
        print("****************************")
        computer_die_value = int(input(f"Enter {second_player_name}'s die [1-6]: "))
        
        if(computer_position + computer_die_value == 100):
                    print("Finish-rule check")
                    print(f"{second_player_name} at {computer_position} : wins at 100")
                    print("Position : ",first_player_name," ",player_position, " | ",second_player_name," 100")
                    print("------------------------")
                    print("Main game resumes")
                    player_position = 7
                    computer_position = 7
                    continue
                    
        
        if(computer_position + computer_die_value > 100):
                    print(f"{second_player_name} at {computer_position} : overshoot")
                    print("Position : ",first_player_name," ",player_position, " | ",second_player_name," ",computer_position)
                    active_player = first_player_name
                    continue
        

        print(second_player_name," enters : ",computer_position," -> ",computer_die_value)
        computer_position += computer_die_value
        print("Position : ",first_player_name," ",player_position, " | ",second_player_name," ",computer_position)
        
        active_player = first_player_name
        print("\n")
        


