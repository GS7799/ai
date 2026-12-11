#2


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def bfs(start, end):
    queue = [[start]]
    visited = []

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node not in visited:
            print(node, end=" ")
            visited.append(node)

            if node == end:
                print("\nShortest Path:", path)
                return

            for next_node in graph[node]:
                queue.append(path + [next_node])

source = input("Enter source: ")
destination = input("Enter destination: ")

print("BFS Traversal:")
bfs(source, destination)
