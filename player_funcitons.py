# players = {
#     "Aled": {
#         {"player_currency" : 100},
#         {
#                 "name": "Frost Blade",
#                 "price": 60,
#                 "rarity": "Epic",
#                 "quantity": 1
      
#           }
#         }
# }
# import loot_classes, items from inventory
from inventory import loot_classes, items
import random

def load_game(players, player_Choice):
    # play_game = (input("\nPlay game(Type Y/N)\n1.Yes\n2.No\n"))
    # player_Choice = True if play_game.upper()=='Y' else False
    if player_Choice:
        print("Choose 1 or 2\n1. New player\n2. Load game\n")
        old_or_new_player = int(input())
        
        if old_or_new_player==1:
            player_name = input("Please enter your name:\t")
            players.update({player_name:{"player_currency": 100, "inventory":{}}})
            print(f'Welcome {player_name}!')
            print(players)
        else:
            player_count = 0 #list the player names
            for name in list(players.keys()):
                
                print(f"{player_count+1}. {name}")
            
            choose_player = int(input("Choose player:"))
            player_name = list(players.keys())[choose_player-1]
            print(f'Welcome back {player_name}!')
        return [players, player_name]

def loot(players, player_name):
    # player_currency = player["player_currency"]
    player = players[player_name]
    # print(players)
    if player["player_currency"]<10:
        print("Not enough currency, check if you can sell something")
                
    else:
        player["player_currency"]-=10
        print(player["player_currency"])
        loot_type = random.choices(loot_classes, [60, 25, 10, 5], k=1)[0]
        # print(loot_type)
        loot_items = items[loot_type].keys()
        loot_item_chosen = random.choice(list(loot_items))
        print(f'loot_item_chosen: {loot_item_chosen}')
        # item_exists = False
        # print(player)
        print(player["inventory"])
        player_inventory = player["inventory"]
        for item in player_inventory.keys():
            if item == loot_item_chosen:
                player_inventory[item]["quantity"]+=1
                break
        else:
            current_loot={
                "price": items[loot_type][loot_item_chosen],
                "rarity" :loot_type,
                "quantity" : 1
            }
            player_inventory[loot_item_chosen]=(current_loot)
            print(player_inventory.items())
    return players
