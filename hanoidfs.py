def hanoi(n, source, destination, auxiliary):
    if n == 1:
        print(source, "->", destination)
        return

    hanoi(n-1, source, auxiliary, destination)

    print(source, "->", destination)

    hanoi(n-1, auxiliary, destination, source)


n = int(input("Enter number of disks: "))

hanoi(n, 'A', 'C', 'B')

print("Total moves:", 2**n - 1)
