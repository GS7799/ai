#Set A)

tree = [
    [3, 5],
    [2, 9]
]

def minimax(tree):
    left = min(tree[0])
    right = min(tree[1])

    if left > right:
        return "Left", left
    else:
        return "Right", right

move, value = minimax(tree)

print("Optimal Move:", move)
print("Utility Value:", value)
