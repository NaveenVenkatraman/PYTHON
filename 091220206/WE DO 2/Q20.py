
position_1 = 0
position_2 = 0
player_1_game_start = False
player_2_game_start = False

active_player = "player_1"

while(True):
    if(active_player == "player_1"):
        print("Next Turn : ",active_player)
        roll = int(input("Die value from 1 to 6 : "))
        if(roll == 1):
            player_1_game_start = True
        if(player_1_game_start): 
            if(roll>0 and roll<7):
                if(position_1 + roll > 20):
                    print("Left in place")
                    active_player = "player_2"
                    continue
                if(position_1 + roll == 20):
                    print("Player 1 Win..!")
                    break
                position_1 += roll
                active_player = "player_2"
            else:
                print("Invalid die Value")
                continue
        
    else:
        print("Next Turn : ",active_player)
        roll = int(input("Die value from 1 to 6 : "))
        if(roll == 1):
            player_2_game_start = True
        if(player_2_game_start):
            if(roll>0 and roll<7):
                if(position_2 + roll > 20):
                    print("Left in place")
                    active_player = "player_1"
                    continue
                if(position_1 + roll == 20):
                    print("Player 2 Win..!")
                    break
                position_2 += roll
                active_player = "player_1"
            else:
                print("Invalid die Value")
                continue
    print("Player 1 :",position_1, "\t","Player 2 :",position_2)
        
