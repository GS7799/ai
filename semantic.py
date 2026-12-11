#set C )

network = {
    "Dog": {"is-a": "Animal"},
    "Animal": {"has-a": "Four Legs"},
    "Cat": {"is-a": "Animal"}
}

def check(animal, property):
    if property in network[animal].values():
        return True

    parent = network[animal].get("is-a")

    if parent:
        return check(parent, property)

    return False

if check("Dog", "Four Legs"):
    print("Dog has four legs")
else:
    print("Dog does not have four legs")
