import json

filepath = 'data/players.json'

def  load_players():
    with open(filepath, 'r') as file:
        players = json.load(file)
    return players
