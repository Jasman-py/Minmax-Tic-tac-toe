import tkinter as tk
import numpy as np

# Constants
PLAYER = 'X'
BOT = 'O'
EMPTY = ' '

# Game board
board = np.full((3, 3), EMPTY)

# Initialize window
root = tk.Tk()
root.title("Unbeatable Tic Tac Toe")

buttons = [[None for _ in range(3)] for _ in range(3)]

# Check winner
def check_winner(bd, player):
    for i in range(3):
        if all(bd[i, :] == player) or all(bd[:, i] == player):
            return True
    if all(np.diag(bd) == player) or all(np.diag(np.fliplr(bd)) == player):
        return True
    return False

# Check for tie
def is_full(bd):
    return not np.any(bd == EMPTY)

# Minimax algorithm
def minimax(bd, is_maximizing):
    if check_winner(bd, BOT):
        return 1
    if check_winner(bd, PLAYER):
        return -1
    if is_full(bd):
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for i in range(3):
            for j in range(3):
                if bd[i, j] == EMPTY:
                    bd[i, j] = BOT
                    score = minimax(bd, False)
                    bd[i, j] = EMPTY
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(3):
            for j in range(3):
                if bd[i, j] == EMPTY:
                    bd[i, j] = PLAYER
                    score = minimax(bd, True)
                    bd[i, j] = EMPTY
                    best_score = min(score, best_score)
        return best_score

# Bot move
def bot_move():
    best_score = -float('inf')
    move = None
    for i in range(3):
        for j in range(3):
            if board[i, j] == EMPTY:
                board[i, j] = BOT
                score = minimax(board, False)
                board[i, j] = EMPTY
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        i, j = move
        board[i, j] = BOT
        buttons[i][j].config(text=BOT, state="disabled")
        check_game_over()

# On button click
def on_click(i, j):
    if board[i, j] == EMPTY:
        board[i, j] = PLAYER
        buttons[i][j].config(text=PLAYER, state="disabled")
        if not check_game_over():
            root.after(100, bot_move)

# Check game result
def check_game_over():
    if check_winner(board, PLAYER):
        show_result("🎉 You Win!")
        return True
    elif check_winner(board, BOT):
        show_result("💻 Bot Wins!")
        return True
    elif is_full(board):
        show_result("It's a Tie!")
        return True
    return False

# Show result in popup
def show_result(message):
    result = tk.Toplevel()
    result.title("Game Over")
    tk.Label(result, text=message, font=('Arial', 18)).pack(padx=20, pady=20)
    tk.Button(result, text="Play Again", command=lambda: [result.destroy(), reset_board()]).pack(pady=10)
    tk.Button(result, text="Exit", command=root.destroy).pack()

# Reset board
def reset_board():
    global board
    board = np.full((3, 3), EMPTY)
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="", state="normal")

# GUI Layout
for i in range(3):
    for j in range(3):
        btn = tk.Button(root, text="", font=('Arial', 24), width=5, height=2,
                        command=lambda i=i, j=j: on_click(i, j))
        btn.grid(row=i, column=j)
        buttons[i][j] = btn

# Run the game
root.mainloop()
