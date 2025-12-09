import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("300x350")
root.resizable(False, False)

player = "X"
board = [""] * 9
buttons = []

def click(i):
    global player

    if board[i] == "":
        board[i] = player
        buttons[i].config(text=player)

        if win(player):
            messagebox.showinfo("Result", f"Player {player} Wins!")
            reset()
        elif "" not in board:
            messagebox.showinfo("Result", "Match Draw!")
            reset()
        else:
            player = "O" if player == "X" else "X"

def win(p):
    patterns = [
        (0,1,2),(3,4,5),(6,7,8),  # Rows
        (0,3,6),(1,4,7),(2,5,8),  # Columns
        (0,4,8),(2,4,6)           # Diagonals
    ]
    return any(board[a] == board[b] == board[c] == p for a,b,c in patterns)

def reset():
    global player, board
    player = "X"
    board = [""] * 9
    for btn in buttons:
        btn.config(text="")

# UI
frame = tk.Frame(root)
frame.pack(pady=20)

for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 22, "bold"),
                    width=4, height=1, command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

tk.Button(root, text="Restart", font=("Arial", 12), command=reset).pack(pady=10)

root.mainloop()
