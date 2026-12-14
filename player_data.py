import json

filepath = 'data/players.json'

def  load_players():
    with open(filepath, 'r') as file:
        players = json.load(file)
    return players

def save_players(players):
    with open('data\players.json', 'w') as file:
        players = json.dump(players, file)