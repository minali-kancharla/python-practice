inventory = {
    "apples": 10,
    "bananas": 5,
    "oranges": 8
}

inventory["grapes"] = 12
inventory.update({"bananas": 9})
inventory.pop("oranges")

print(inventory)