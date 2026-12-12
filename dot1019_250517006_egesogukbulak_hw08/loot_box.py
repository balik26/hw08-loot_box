import random
def open_box():
    gold = random.randint(20, 100)
    item = random.choice(["sword", "shield", "potion", "armor"])
    bag = {"gold": gold, "item": item}
    return bag      
if __name__ == "__main__":
    print("Test :" , open_box())