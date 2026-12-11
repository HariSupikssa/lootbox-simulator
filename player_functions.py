import random

import sys 

from inventory import items, loot_classes



def load_game(players, player_Choice):
    if player_Choice:
        print("Choose 1 or 2\n1. New player\n2. Load game\n")
        old_or_new_player = int(input())
        
        if old_or_new_player==1:
            while True:
                player_name = input("Please enter your name:\t").strip()
                if not player_name:
                    print("Name can't be empty")
                elif player_name in list(players.keys()) or player_name=="":
                    print('Username already exists, choose another one.')
                else:
                    break
            players.update({player_name:{"player_currency": 100, "inventory":{}}})
            print(f'Welcome {player_name}!')
            # print(players)
        else:
            # player_count = 0 #list the player names
            for index, name in enumerate(players.keys(), start =1):
                print(f"{index}. {name}")
            
            choose_player = int(input("Choose player:"))
            player_name = list(players.keys())[choose_player-1]
            print(f'Welcome back {player_name}!')
        return [players, player_name]

def loot(players, player_name):
    loot_boxes = {'Free' : 0, 'Standard' : 20, 'Deluxe' : 50, 'Artisian' : 90}
    loot_box_list = list(loot_boxes.items())
    print(loot_boxes)
    box_chosen = int(input("Choose the loot box to open:"))

    if not box_chosen in range(1, 5):
        print("Choose a valid lootbox")
        return players

    player = players[player_name]
    # print(player)
    # print(loot_box_list[box_chosen])
    
    if player["player_currency"]<loot_box_list[box_chosen-1][1]:
        print("Not enough currency, check if you can sell something")
    else:
        # player["player_currency"]-=10
        match box_chosen:
            case 1:
                loot_type = random.choices(loot_classes, [70, 23, 6, 1], k=1)[0]
                print(loot_type)
                
            case 2:
                loot_type = random.choices(loot_classes, [40, 42, 15, 3], k=1)[0]
                
            case 3:
                loot_type = random.choices(loot_classes, [15, 35, 40, 10], k=1)[0]
               
            case 4:
                loot_type = random.choices(loot_classes, [0, 15, 50, 35], k=1)[0]
               
            case _:
                print("Enter a valid number.(1-4)")
        chosen_price = list(loot_boxes.values())[box_chosen-1]
        print(f'Chosen lootboxprice: {chosen_price}')
        player["player_currency"]-= list(loot_boxes.values())[box_chosen-1]
        loot_items = items[loot_type].keys()
        loot_item_chosen = random.choice(list(loot_items))
        print(f'loot_item_chosen: {loot_item_chosen}')
        print(f'currency remaining: {player["player_currency"]}')
        # print(player["inventory"])
        player_inventory = player["inventory"]
        for item in list(player_inventory.keys()):
            if item == loot_item_chosen:
                player_inventory[item]["quantity"]+=1
                break
        else:
            current_loot={
                "price": items[loot_type][loot_item_chosen],
                "rarity" :loot_type,
                "quantity" : 1
            }
            for key, value in list(current_loot.items()):
                print(f'{key}:{value}')
            player_inventory[loot_item_chosen]=(current_loot)
            # print(player_inventory.items())
    return players
    

def sell(players, player_name):
    player = players[player_name]

    view(player, player_name)
    item_to_sell = {}
    while True:
        
        inventory = player["inventory"]
        artifact_to_sell = input("Enter the item name to sell:")
        if artifact_to_sell == "quit":
            break
        while True:
            if artifact_to_sell in list(inventory.keys()):
                artifact_quantity = inventory[artifact_to_sell]["quantity"]
                break
                
            else:
                print('Invalid name')

        while True:
            artifact_quantity_to_sell = int(input('Enter quantity to sell'))
            if artifact_quantity_to_sell not in range(1, artifact_quantity+1):
                print('Choose a valid quantity')
            else:
                break
        item_to_sell[artifact_to_sell] = {"quantity": artifact_quantity_to_sell, "price": inventory[artifact_to_sell]["price"]}
    print(item_to_sell)
    print('Chosen Items to sell:')
    print('Item name\tTotalPrice\tQuantity')
    for item, item_properties in list(item_to_sell.items()):
        print(f'{item}\t{item_properties["price"]*item_properties["quantity"]}\t{item_properties["quantity"]}')

    confirm_sell = int(input("Confirm selling. (Choose 1 or 2)\n1. Yes\n2. No\n"))
    if confirm_sell==1:
        for item, item_properties in list(item_to_sell.items()):
            if item_properties["quantity"] == player["inventory"][item]["quantity"]:
                player["inventory"].pop(item)
                
            else:
                player["inventory"][item]["quantity"] -= item_properties["quantity"]
            player["player_currency"] += item_properties["price"]*item_properties["quantity"]
    
    return players
    
def view(player, player_name):
    print(f'{player_name}\nCurrency: {player["player_currency"]}')
    print('Item name\tPrice\tRarity\tQuantity')

    for item, item_properties in list(player["inventory"].items()):
        print(f'{item}\t', end = "")
        for item_property in list(item_properties.values()):
            print(f'{item_property}\t', end = "")
        print()
    
