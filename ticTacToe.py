# Tic Tac Toe Game

board = [" " for _ in range(9)]

def print_board():
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])

def check_winner(player):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in win_combos:
        a, b, c = combo
        if board[a] == board[b] == board[c] == player:
            return combo
    return None

def is_full():
    return " " not in board

def play():
    print("Welcome to Tic Tac Toe!")

    player1_name = input("Enter name for Player 1 (X): ")
    player2_name = input("Enter name for Player 2 (O): ")

    names = {"X": player1_name, "O": player2_name}

    current_player = "X"
    print("Positions are numbered 1-9 like this:")
    print("1 | 2 | 3")
    print("4 | 5 | 6")
    print("7 | 8 | 9")

    while True:
        print_board()
        pos = input(names[current_player] + " (" + current_player + "), enter position (1-9): ")

        if not pos.isdigit() or int(pos) < 1 or int(pos) > 9:
            print("Invalid input, try again.")
            continue

        pos = int(pos) - 1

        if board[pos] != " ":
            print("That spot is already taken, try again.")
            continue

        board[pos] = current_player

        winning_combo = check_winner(current_player)
        if winning_combo:
            print_board()
            line = str(winning_combo[0]+1) + ", " + str(winning_combo[1]+1) + ", " + str(winning_combo[2]+1)
            other_player = "O" if current_player == "X" else "X"
            print("Winning line: " + line)
            print(names[current_player] + " wins this game!")
            print(names[other_player] + " loses.")
            break

        if is_full():
            print_board()
            print("It's a draw!")
            break

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

play()