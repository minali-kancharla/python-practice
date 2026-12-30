def outer(name1):
    def inner(name2):
        return f"{name1} says hello to {name2}"

    return inner

a = outer("alex")
print(a("minali"))