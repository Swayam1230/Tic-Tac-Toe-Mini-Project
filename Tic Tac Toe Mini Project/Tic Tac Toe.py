import tkinter as tk
import math
from tkinter import messagebox

board = [" " for _ in range(9)]

def check_winner(b, player):
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], 
        [0, 3, 6], [1, 4, 7], [2, 5, 8], 
        [0, 4, 8], [2, 4, 6]            
    ]
    for combo in win_combos:
        if all(b[i] == player for i in combo):
            return True
    return False

def is_full(b):
    return " " not in b

def minimax(b, depth, is_maximizing):
    if check_winner(b, "O"):
        return 1
    if check_winner(b, "X"):
        return -1
    if is_full(b):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth + 1, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth + 1, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score

def get_best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

def on_click(i):
    if board[i] == " " and not game_over():
        board[i] = "X"
        buttons[i].config(text="X", state="disabled")
        if check_winner(board, "X"):
            end_game("You win!")
            return
        elif is_full(board):
            end_game("It's a draw!")
            return

        ai_move = get_best_move()
        board[ai_move] = "O"
        buttons[ai_move].config(text="O", state="disabled")
        if check_winner(board, "O"):
            end_game("AI wins!")
        elif is_full(board):
            end_game("It's a draw!")

def game_over():
    return check_winner(board, "X") or check_winner(board, "O") or is_full(board)

def end_game(message):
    messagebox.showinfo("Game Over", message)
    for btn in buttons:
        btn.config(state="disabled")

def reset_game():
    global board
    board = [" " for _ in range(9)]
    for i in range(9):
        buttons[i].config(text=" ", state="normal")

root = tk.Tk()
root.title("Tic-Tac-Toe (You vs AI)")
buttons = []

frame = tk.Frame(root)
frame.pack()

for i in range(9):
    btn = tk.Button(frame, text=" ", font=("Helvetica", 24), width=5, height=2,
                    command=lambda i=i: on_click(i))
    btn.grid(row=i // 3, column=i % 3)
    buttons.append(btn)

reset_button = tk.Button(root, text="Reset Game", font=("Helvetica", 14), command=reset_game)
reset_button.pack(pady=10)

root.mainloop()