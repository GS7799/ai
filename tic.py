#set c 



board = [" "] * 9

win = [(0,1,2), (3,4,5), (6,7,8),
       (0,3,6), (1,4,7), (2,5,8),
       (0,4,8), (2,4,6)]

def check():
    for a,b,c in win:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

def minimax(player):
    if check() == "O":
        return 1
    if check() == "X":
        return -1
    if " " not in board:
        return 0

    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = player
            next_player = "X" if player == "O" else "O"
            scores.append(minimax(next_player))
            board[i] = " "

    return max(scores) if player == "O" else min(scores)

while True:
    print(board[0:3])
    print(board[3:6])
    print(board[6:9])

    # Human move
    pos = int(input("Enter position (1-9): ")) - 1

    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position!")
        continue

    board[pos] = "X"

    if check() == "X":
        print("You Win!")
        break

    if " " not in board:
        print("Draw!")
        break

    # Computer move
    best = -100
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax("X")
            board[i] = " "

            if score > best:
                best = score
                move = i

    board[move] = "O"

    if check() == "O":
        print("Computer Wins!")
        break

    if " " not in board:
        print("Draw!")
        break

print("Final Board:")
print(board[0:3])
print(board[3:6])
print(board[6:9])
