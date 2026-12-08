import player_functions

players = {
    "Aled": {
        "player_currency" : 100,
        "inventory":
            {
                "Frost Blade":
                    {
                        "price": 60,
                        "rarity": "Epic",
                        "quantity": 5
                    }
            }
          },
    "January": {
            "player_currency" : 100,
            "inventory":
                {
                    "Frost Blade":
                        {
                            "price": 60,
                            "rarity": "Epic",
                            "quantity": 2
                        }
                }
              }
        
}
play_game = int(input("\nPlay game(choose 1 or 2)\n1.Yes\n2.No\n"))
player_Choice = True if play_game==1 else False
if not player_Choice:
    print("Byee")
    exit()
players, player_name = player_functions.load_game(players, player_Choice)
# print(f'Player name: {player_name}')
    
while player_Choice:
    
    if not player_Choice:
        break
    optionsLootOrSell = int(input("Would you like to\n1. Loot\n2. Sell\n3. View\n4. Quit\n"))
    player = players[player_name]
    print(f'currency remaining: {player["player_currency"]}')
    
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
