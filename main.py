import sys

import player_functions
from player_data import load_players, save_players

if __name__ == '__main__': 
    while True:
        try: 
            play_game = int(input("\nPlay game(choose 1 or 2)\n1.Yes\n2.No\n"))
        except ValueError:
            print("Invalid input, please enter a number.")
            continue
        else:
            if not play_game in [1, 2]:
                print("Invalid input, please enter 1 or 2.")
                continue
            break
    player_Choice = play_game
    if player_Choice == 2:
        print("Byee")
        sys.exit()
    players = load_players()
    players, player_name = player_functions.load_game(players, player_Choice)
    save_players(players)
    if player_name is None:
        sys.exit()
    # print(f'Player name: {player_name}')
        
    while player_Choice:
        try:
            optionsLootOrSell = int(input("Would you like to\n1. Loot\n2. Sell\n3. View\n4. Quit\n"))
        except ValueError:
            print("Invalid input, please enter a number.")
            continue
        player = players[player_name]
        # print(f'Currency remaining: {player["player_currency"]}')
        
        match optionsLootOrSell:
            case 1:
                players = player_functions.loot(players, player_name)
            case 2:
                players = player_functions.sell(players, player_name)
            case 3:
                player_functions.view(player, player_name)
            case 4:
                player_Choice=False
            case _:
                print("Choose a valid option.")
        save_players(players)
