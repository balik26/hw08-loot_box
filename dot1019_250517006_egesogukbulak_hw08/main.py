import json
from datetime import datetime
import loot_box
try:
    with open("hero.json", "r") as f:
        hero = json.load(f)
        print(f"Welcome back, {hero['name']}!")
except FileNotFoundError:
    hero = {"gold": 0, "level": 1, "bag": [], "last played": ""}
gold, item = loot_box.open_box()
hero["gold"] += gold
hero["bag"].append(item)
now = datetime.now().strftime("%Y %m %d - %H:%M")
hero["last played"] = now
with open("hero.json", "w") as f:
    json.dump(hero, f, indent=4)
print(f"You opened a loot box and found a {item} and {gold} gold!")
        