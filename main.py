import requests

import requests
import json

url = "https://swapi.dev/api/planets/"
all_planets = []

while url:
    res = requests.get(url)
    res.raise_for_status()
    
    data = res.json()
    
    all_planets.extend(data["results"])  # adiciona na lista
    url = data["next"]  # próxima página

# salvar tudo em JSON
with open("data/planets.json", "w", encoding="utf-8") as f:
    json.dump(all_planets, f, indent=4, ensure_ascii=False)

print("Salvo com sucesso!")



