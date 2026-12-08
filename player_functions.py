from inventory import loot_classes, items
import random

def load_game(players, player_Choice):
    # play_game = (input("\nPlay game(Type Y/N)\n1.Yes\n2.No\n"))
    # player_Choice = True if play_game.upper()=='Y' else False
    if player_Choice:
        print("Choose 1 or 2\n1. New player\n2. Load game\n")
        old_or_new_player = int(input())
        
        if old_or_new_player==1:
            while True:
                player_name = input("Please enter your name:\t").strip()
                if not player_name:
                    print("Name can't be empty")
                elif player_name in players.keys() or player_name=="":
                    print(f'Username already exists, choose another one.')
                else:
                    break
            players.update({player_name:{"player_currency": 100, "inventory":{}}})
            print(f'Welcome {player_name}!')
            # print(players)
        else:
            player_count = 0 #list the player names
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
                pass
        chosen_price = list(loot_boxes.values())[box_chosen-1]
        print(f'Chosen lootboxprice: {chosen_price}')
        player["player_currency"]-= list(loot_boxes.values())[box_chosen-1]
        loot_items = items[loot_type].keys()
        loot_item_chosen = random.choice(list(loot_items))
        print(f'loot_item_chosen: {loot_item_chosen}')
        print(f'currency remaining: {player["player_currency"]}')
        # print(player["inventory"])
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
            for key, value in list(current_loot.items()):
                print(f'{key}:{value}')
            player_inventory[loot_item_chosen]=(current_loot)
            # print(player_inventory.items())
    return players
    

def sell(players, player_name):
    player = players[player_name]
    print(f'{player_name}\nCurrency: {player["player_currency"]}')
    print('Item name\tPrice\tRarity\tQuantity')
    for item, item_properties in list(player["inventory"].items()):
        if item_properties.get("quantity")>1:
            print(f'{item}\t', end = "")
            for item_property in list(item_properties.values()):
                print(f'{item_property}\t', end = "")
            print()
    print("selling duplicates")
    for item, item_properties in list(player["inventory"].items()):
        item_quantity = item_properties.get("quantity")
        if item_quantity>1:
            player["player_currency"] += (item_quantity-1)*item_properties.get("price")
            player["inventory"][item]["quantity"]= 1
            print(f'{item}\t', end = "")
            for item_property in list(item_properties.values()):
                print(f'{item_property}\t', end = "")
            print()
    return players
    
def view(player, player_name):
    print(f'{player_name}\nCurrency: {player["player_currency"]}')
    print('Item name\tPrice\tRarity\tQuantity')

    for item, item_properties in list(player["inventory"].items()):
        print(f'{item}\t', end = "")
        for item_property in list(item_properties.values()):
            print(f'{item_property}\t', end = "")
        print()
    
