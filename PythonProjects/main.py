import requests

URL = 'https://api.pokemonbattle.ru/v2/'
TOKEN = 'USER_TOKEN'
HEADER = {'Content-Type':'application/json', 'trainer_token': TOKEN}
body_create = {"name": "Nikari", "photo_id": 66}

body_change = {"pokemon_id": "372822", "name": "Mikari","photo_id": 2}

responce_create = requests.post (url=f'{URL}pokemons', headers = HEADER, json = body_create)
print(responce_create.text)

message = responce_create.json()['message']
print(message)

responce_change = requests.put (url=f'{URL}pokemons', headers = HEADER, json = body_change)

message = responce_change.json()['message']
print(message)


