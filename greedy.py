# 2 


graph = {
    'Pune': ['Mumbai', 'Nashik'],
    'Mumbai': ['Delhi'],
    'Nashik': ['Delhi'],
    'Delhi': ['Jaipur'],
    'Jaipur': []
}

h = {
    'Pune': 1600,
    'Mumbai': 1400,
    'Nashik': 1200,
    'Delhi': 280,
    'Jaipur': 0
}

def greedy(start, goal):
    queue = [start]
    visited = []

    while queue:
        city = min(queue, key=lambda x: h[x])
        queue.remove(city)

        if city == goal:
            print("Greedy Path:", visited + [city])
            print("Nodes Expanded:", len(visited))
            return

        visited.append(city)
        queue.extend(graph[city])


start = input("Enter starting city: ")
goal = input("Enter goal city: ")

greedy(start, goal)
