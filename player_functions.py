import random

import sys 

from inventory import items, loot_classes



def load_game(players, player_Choice):
    if player_Choice:
        while True:
            print("Choose 1 or 2\n1. New player\n2. Load game\n")
            old_or_new_player = int(input())
            if old_or_new_player ==2 :
                if not players:
                    print("No players found, please create a new player")
                    continue
                print("Choose 1 or 2\n1. Select player\n2. Delete player\n3. Back")
                select_or_delete = int(input())
                if select_or_delete == 3:
                    continue
                for index, name in enumerate(players.keys(), start =1):
                     print(f"{index}. {name}")
                if select_or_delete == 1:
                    while True:
                        choose_player = int(input("Choose player:"))
                        if choose_player in range(1, len(players)+1):
                            player_name = list(players.keys())[choose_player-1]
                            print(f'Welcome back {player_name}!')
                            break
                        else:
                            print("Invalid player choice.")
                    break
                elif select_or_delete == 2:
                    player_to_delete = input('Enter player name to delete:')
                    if player_to_delete in players:
                        players.pop(player_to_delete)
                        print('Player deleted')
                
    # if player_Choice:
    #     while True:
    #         print("Choose 1 or 2\n1. New player\n2. Load game\n")
    #         old_or_new_player = int(input())
    #         if old_or_new_player ==2 :
    #             if not players:
    #                 print("No players found, please create a new player")
    #             else:
    #                 while True:
    #                     for index, name in enumerate(players.keys(), start =1):
    #                         print(f"{index}. {name}")

    #                     choose_player = int(input("Choose player:"))
    #                     if choose_player in range(1, len(players)+1):
    #                         player_name = list(players.keys())[choose_player-1]
    #                         print(f'Welcome back {player_name}!')
    #                         break
    #                     else:
    #                         print("Invalid player choice.")
    #                 break

    #         elif old_or_new_player==1:
    #             while True:
    #                 player_name = input("Please enter your name:\t").strip()
    #                 if not player_name:
    #                     print("Name can't be empty")
    #                 elif player_name in players:
    #                     print('Username already exists, choose another one.')
    #                 else:
    #                     break
    #             players.update({player_name:{"player_currency": 100, "inventory":{}}})
    #             print(f'Welcome {player_name}!')
 
        return [players, player_name]
    else:
        return [players, None]

def loot(players, player_name):
    loot_boxes = {'Free' : 0, 'Standard' : 20, 'Deluxe' : 50, 'Artisian' : 90}
    # loot_box_list = list(loot_boxes.items())
    print(loot_boxes)
    while True:

        box_chosen = int(input("Choose the loot box to open:"))
        if not box_chosen in range(1, 5):
            print("Choose a valid lootbox")
        else:
            break

    player = players[player_name]
    # print(player)
    # print(loot_box_list[box_chosen])
    player_currency = player["player_currency"]
    chosen_price = list(loot_boxes.values())[box_chosen-1]
    if player_currency < chosen_price:
        print("Not enough currency, check if you can sell something")
    else:
        # player["player_currency"]-=10
        loot_probability = {
            1:[70, 23, 6, 1],
            2:[40, 42, 15, 3],
            3:[15, 35, 40, 10],
            4:[0, 15, 50, 35]}
        loot_type = random.choices(loot_classes, loot_probability[box_chosen], k=1)[0]
        print(f'Chosen lootboxprice: {chosen_price}')
        player["player_currency"]-= chosen_price
        loot_items = items[loot_type].keys()
        loot_item_chosen = random.choice(list(loot_items))
        print(f'loot_item_chosen: {loot_item_chosen}')
        print(f'currency remaining: {player["player_currency"]}')
        # print(player["inventory"])
        player_inventory = player["inventory"]
        if loot_item_chosen in player_inventory:
            player_inventory[loot_item_chosen]["quantity"]+=1
        else:
            player_inventory[loot_item_chosen]={
                "price": items[loot_type][loot_item_chosen],
                "rarity" :loot_type,
                "quantity" : 1
            }
        # print(player_inventory.items())
    return players
    

def sell(players, player_name):
    player = players[player_name]

    view(player, player_name)
    item_to_sell = {}
    # while True:
        
    inventory = player["inventory"]
    if not inventory:
        print("No items to sell")
        return players
    while True:
        artifact_to_sell = input("Enter the item name to sell:")
        if artifact_to_sell == "quit":
            break
        if artifact_to_sell == "done":
            if not item_to_sell:
                print("No items chosen to sell")
                continue
            print(item_to_sell)
            print('Chosen Items to sell:')
            print('Item name\tTotalPrice\tQuantity')
            for item, item_properties in item_to_sell.items():
                print(f'{item}\t{item_properties["price"]*item_properties["quantity"]}\t{item_properties["quantity"]}')

            confirm_sell = int(input("Confirm selling. (Choose 1 or 2)\n1. Yes\n2. No\n"))
            if confirm_sell==1:
                for item, item_properties in list(item_to_sell.items()):
                    if item_properties["quantity"] == player["inventory"][item]["quantity"]:
                        player["inventory"].pop(item)
                    else:
                        player["inventory"][item]["quantity"] -= item_properties["quantity"]
                    player["player_currency"] += item_properties["price"]*item_properties["quantity"]
                    item_to_sell.pop(item)
                break
            else:
                continue
        elif artifact_to_sell not in inventory:
            print('Invalid name')
            continue
        artifact_quantity = inventory[artifact_to_sell]["quantity"]
        while True:
            artifact_quantity_to_sell = int(input('Enter quantity to sell'))
            if artifact_quantity_to_sell not in range(1, artifact_quantity+1):
                print('Choose a valid quantity')
                continue
            item_to_sell[artifact_to_sell] = {"quantity": artifact_quantity_to_sell, "price": inventory[artifact_to_sell]["price"]}
            break    
    return players
    
def view(player, player_name):
    print(f'{player_name}\nCurrency: {player["player_currency"]}')
    print('Item name\tPrice\tRarity\tQuantity')

    for item, item_properties in list(player["inventory"].items()):
        print(f'{item}\t', end = "")
        for item_property in list(item_properties.values()):
            print(f'{item_property}\t', end = "")
        print()
    
