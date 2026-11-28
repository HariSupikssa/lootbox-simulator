import random
player1 = [
        # {
        #         "name": "Frost Blade",
        #         "price": 60,
        #         "rarity": "Epic"
      
        #   }
        ]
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
    player_currency = 100
while player_Choice:
    # play_game = (input("\nPlay game(Type Y/N)\n1.Yes\n2.No\n"))
    
    # player_Choice = True if play_game.upper()=='Y' else False
    if not player_Choice:
        break
    optionsLootOrSell = input("1. Loot\n2. Sell\n3. View\n4. Quit\n").upper()

    
    if optionsLootOrSell == "L":
        if player_currency<10:
            print("Not enough currency, check if you can sell something")
            
        else:
            player_currency-=10
            loot_class_chosen = random.randint(1,100)
            print(f'loot_class_chosen: {loot_class_chosen}')
            
            if 100>=loot_class_chosen>40:
                loot_type =loot_classes[0]
            elif 40>=loot_class_chosen>15:
                loot_type =loot_classes[1]
            elif 15>=loot_class_chosen>5:
                loot_type =loot_classes[2]
            else:
                loot_type =loot_classes[3]
            print(f'loot_type: {loot_type}')
            
            
            loot_items = items[loot_type].keys()
            loot_item_choosen = random.choice(list(loot_items))
            print(f'loot_item_choosen: {loot_item_choosen}')
            
                    
            current_loot={"name": loot_item_choosen, "price": items[loot_type][loot_item_choosen], "rarity": loot_type}
            
            player1.append(current_loot)
            print(player1)
    elif optionsLootOrSell=="S":
        pass
    elif optionsLootOrSell=="V":
        pass
    else:
        player_Choice=False
        
    
    
    

    




