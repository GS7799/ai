#Set B 1

clauses = [
    ["NOT Human(x)", "Mortal(x)"],
    ["Human(Ram)"],
    ["NOT Mortal(Ram)"]
]

print("CNF Clauses:")
for c in clauses:
    print(c)

print("\nApplying Resolution:")

print("Human(Ram) + NOT Human(Ram)")
print("Mortal(Ram)")

print("Mortal(Ram) + NOT Mortal(Ram)")
print("Empty Clause: []")

print("\nResult: Ram is Mortal")
print("Statement Proved!")
