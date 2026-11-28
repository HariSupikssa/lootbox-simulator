import random

# for i in range(1, ):
#     player[i].setordefault("name", loot_item_choosen)
        
players = {
    "Aled": [
        {"player_currency" : 100},
        {
                "name": "Frost Blade",
                "price": 60,
                "rarity": "Epic",
                "quantity": 1
      
          }
        ]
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
    player_currency = 100 #player is assigned 100 coins
    print("Choose 1 or 2\n1. New player\n2. Load game\n")
    old_or_new_player = int(input())
    
    if old_or_new_player==1:
        player_name = input("Please enter your name:\t")
        print(f'Welcome {player_name}!')
        
    else:
        player_count = 0 #list the player names
        for name in list(players.keys()):
            
            print(f"{player_count+1}. {name}")
        
        choose_player = int(input("Choose player:"))
        player_name = list(players.keys())[choose_player-1]
        '''
        players => dictionary
        players.keys() => player names
        list[players.keys()]=> ['player1','player2']
        
        '''
        print(f'Welcome back {player_name}!')

    
while player_Choice:
    
    if not player_Choice:
        break
    optionsLootOrSell = input("Would you like to\n1. Loot\n2. Sell\n3. View\n4. Quit\n").upper()
    player = players[player_name]
    # "Aled": [{},{}...etc]
    player_currency = list(player[0].values())[0]
    '''
    player[0] => index 0 stores player's currency as a key-val pair
    '''
    print(f'currency remaining: {player_currency}')

    match optionsLootOrSell:
        case "L":
            if player_currency<10:
                print("Not enough currency, check if you can sell something")
                
            else:
                player[0]["player_currency"]-=10
                # player_currency-=10
                loot_class_chosen = random.randint(1,100)
                print(f'loot_class_chosen: {loot_class_chosen}')
                
                if loot_class_chosen in range(41,101):
                    loot_type =loot_classes[0]
                elif loot_class_chosen in range(16, 40):
                    loot_type =loot_classes[1]
                elif loot_class_chosen in range(6,15):
                    loot_type =loot_classes[2]
                else:
                    loot_type =loot_classes[3]
                print(f'loot_type: {loot_type}')
                
                #items=>Rarity=>item_name: price
                loot_items = items[loot_type].keys()
                loot_item_choosen = random.choice(list(loot_items))
                print(f'loot_item_choosen: {loot_item_choosen}')
                item_exists = False
                for i in range(1,len(player)):
                    if loot_item_choosen in list(player[i].values()):
                        item_exists = True
                        item_index = i
                        break
                if item_exists:
                        player[i]["quantity"] +=1
                else:
                    current_loot={
                        "name":loot_item_choosen,
                        "price": items[loot_type][loot_item_choosen],
                        "rarity" :loot_type,
                        "quantity" : 1
                    }
                    player.append(current_loot)
                    print(player)
                    
        case "S":
            # print(f'{player_name}\nCurrency: {player_currency}')
            # print('Item name\tPrice\tRarity\tQuantity')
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
        
    
    
    

    




