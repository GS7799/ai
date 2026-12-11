#set B ) 1


graph = {
    'Pune': [('Mumbai', 150), ('Nashik', 210)],
    'Mumbai': [('Delhi', 1400)],
    'Nashik': [('Delhi', 1200)],
    'Delhi': [('Jaipur', 280)],
    'Jaipur': []
}

h = {'Pune': 1600, 'Mumbai': 1400,
     'Nashik': 1200, 'Delhi': 280, 'Jaipur': 0}

def astar(start, goal):
    queue = [(start, 0, [start])]

    while queue:
        city, cost, path = min(
            queue, key=lambda x: x[1] + h[x[0]])

        queue.remove((city, cost, path))

        if city == goal:
            print("Shortest Path:", path)
            print("Total Path Cost:", cost)
            return

        for next_city, distance in graph[city]:
            if next_city not in path:
                queue.append((next_city, cost + distance,
                              path + [next_city]))

    print("Path not found")


start = input("Enter starting city: ")
goal = input("Enter goal city: ")

astar(start, goal)
