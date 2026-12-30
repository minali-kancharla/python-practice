animals = ("otter", "cat", "dog")
animals += ("cat",)

temp = list(animals)
temp.remove("cat")
animals = tuple(temp)

print(animals)