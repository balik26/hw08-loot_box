import random
def open_box():
    item = random.choice(["Potion", "Scroll", "Gem"])
    gold = random.randint(20,100)
    return gold,item
if __name__ == "__main__":
    print(open_box())
