import random

players = {
    "Aled": {
        "player_currency" : 100,
        "inventory":
            {
                "Frost Blade":
                    {
                        "price": 60,
                        "rarity": "Epic",
                        "quantity": 1
                    }
            }
          }
        
}
loot_classes = ['Common', 'Rare', 'Epic', 'Legendary']
items = {
        "Common": {
            "Wooden Shield": 5,
            "Rusty Dagger": 4,
            "Leather Boots": 6,
            "Healing Herb": 3,
            "Iron Helmet": 8
        },
    
        "Rare": {
            "Magic Potion": 15,
            "Silver Sword": 20,
            "Crystal Staff": 25,
            "Enchanted Bow": 22,
            "Knight Armor": 18
        },
    
        "Epic": {
            "Dragon Sword": 50,
            "Phoenix Feather": 45,
            "Shadow Cloak": 40,
            "Thunder Hammer": 55,
            "Frost Blade": 60
        },
    
        "Legendary": {
            "Golden Crown": 100,
            "Infinity Gauntlet": 150,
            "Celestial Blade": 200,
            "Dragon Heart": 175,
            "Eternal Orb": 250
        }
    }
play_game = (input("\nPlay game(Type Y/N)\n1.Yes\n2.No\n"))
player_Choice = True if play_game.upper()=='Y' else False
if player_Choice:
    print("Choose 1 or 2\n1. New player\n2. Load game\n")
    old_or_new_player = int(input())
    
    if old_or_new_player==1:
        player_name = input("Please enter your name:\t")
        players.update({player_name:{"player_currency": 100}})
        print(f'Welcome {player_name}!')
        print(players)
        
    else:
        player_count = 0 #list the player names
        for name in list(players.keys()):
            
            print(f"{player_count+1}. {name}")
        
        choose_player = int(input("Choose player:"))
        player_name = list(players.keys())[choose_player-1]
        print(f'Welcome back {player_name}!')

    
while player_Choice:
    
    if not player_Choice:
        break
    optionsLootOrSell = input("Would you like to\n1. Loot\n2. Sell\n3. View\n4. Quit\n").upper()
    player = players[player_name]
    player_currency = player["player_currency"]
    print(f'currency remaining: {player_currency}')
    match optionsLootOrSell:
        case "L":
            if player_currency<10:
                print("Not enough currency, check if you can sell something")
                
            else:
                player["player_currency"]-=10
                print(player["player_currency"])
                loot_type = random.choices(loot_classes, [60, 25, 10, 5], k=1)[0]
                print(loot_type)
                #items=>Rarity=>item_name: price
                loot_items = items[loot_type].keys()
                loot_item_chosen = random.choice(list(loot_items))
                print(f'loot_item_chosen: {loot_item_chosen}')
                item_exists = False
                print(player)
                print(player["inventory"])
                player_inventory = player["inventory"]
              
                for i in range(1,len(player)):
                    if loot_item_chosen in list(player_inventory.keys()):
                        item_exists = True
                        item_index = i
                        break
                if item_exists:
                        print(player_inventory[loot_item_chosen]["quantity"])
                        player_inventory[loot_item_chosen]["quantity"]+= 1
                        print(player_inventory[loot_item_chosen]["quantity"])
                else:
                    current_loot={
                        # "name":loot_item_choosen,
                        "price": items[loot_type][loot_item_chosen],
                        "rarity" :loot_type,
                        "quantity" : 1
                    }
                    player_inventory[loot_item_chosen]=(current_loot)
                    print(player_inventory.items())
                    
        case "S":
            print(f'{player_name}\nCurrency: {player_currency}')
            print('Item name\tPrice\tRarity\tQuantity')
            pass
        case "V":
            print(f'{player_name}\nCurrency: {player_currency}')
            print('Item name\tPrice\tRarity\tQuantity')
            
            #0=> player currency, len(player) when player_item_count=1 is 2
            for item in range(1,len(player)):
                for item_property in list(player[item].values()):
                    print(f'{item_property}\t', end = "")
                print()
            # print(list(player[i].values()))
            # print()
            
            
            # print(list(player[1].values()))
            # print(player[1])
        case _:
            player_Choice=False
        
    
    
    

    




