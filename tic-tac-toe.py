# Tic Tac Toe - Two Player Game

board = [" "] * 9

def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def is_winner(player):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
        (0, 4, 8), (2, 4, 6)               # diagonals
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in wins)

def is_draw():
    return " " not in board

def play_game():
    current = "X"

    while True:
        print_board()
        try:
            move = int(input(f"Player {current}, choose a position (1-9): ")) - 1
        except ValueError:
            print("Invalid input. Enter a number between 1 and 9.")
            continue

        if move < 0 or move > 8:
            print("Position out of range. Try again.")
            continue

        if board[move] != " ":
            print("That spot is already taken. Try again.")
            continue

        board[move] = current

        if is_winner(current):
            print_board()
            print(f"🎉 Player {current} wins!")
            break

        if is_draw():
            print_board()
            print("🤝 It's a draw!")
            break

        # Switch player
        current = "O" if current == "X" else "X"


if __name__ == "__main__":
    play_game()
