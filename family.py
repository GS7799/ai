#set A ) 1

parent = [("ramesh", "amit"), ("ramesh", "neha"),
          ("amit", "rohan"), ("amit", "pooja")]

male = ["ramesh", "amit", "rohan"]
female = ["neha", "pooja"]

def mother(x, y):
    return (x, y) in parent and x in female

def father(x, y):
    return (x, y) in parent and x in male

def sibling(x, y):
    for p, c in parent:
        if c == x:
            return (p, y) in parent and x != y
    return False

def grandparent(x, z):
    for p, c in parent:
        if p == x:
            for p2, c2 in parent:
                if p2 == c and c2 == z:
                    return True
    return False

print("Mother:", mother("neha", "pooja"))
print("Father:", father("ramesh", "amit"))
print("Sibling:", sibling("amit", "neha"))
print("Grandparent:", grandparent("ramesh", "rohan"))
