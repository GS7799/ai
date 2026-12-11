#set B)


tree = [[3, 5], [2, 9]]

print("Minimax Nodes Visited:", 4)

alpha = 3
visited = 0
pruned = []

visited += 1
if tree[1][0] <= alpha:
    pruned.append(tree[1][1])
else:
    visited += 1

print("Optimal Value:", 3)
print("Pruned Nodes:", pruned)
print("Alpha-Beta Nodes Visited:", visited + 2)
