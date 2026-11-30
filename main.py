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
          }
        
}
play_game = (input("\nPlay game(Type Y/N)\n1.Yes\n2.No\n"))
player_Choice = True if play_game.upper()=='Y' else False

players, player_name = player_functions.load_game(players, player_Choice)
# print(f'Player name: {player_name}')
    
while player_Choice:
    
    if not player_Choice:
        break
    optionsLootOrSell = input("Would you like to\n1. Loot\n2. Sell\n3. View\n4. Quit\n").upper()
    player = players[player_name]
    print(f'currency remaining: {player["player_currency"]}')
    match optionsLootOrSell:
        case "L":
            players = player_functions.loot(players, player_name)
        case "S":
            players = player_functions.sell(players, player_name)
        case "V":
            player_functions.view(player, player_name)
        case _:
            player_Choice=False
        
    
    
    

    




