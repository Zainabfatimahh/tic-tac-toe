import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("300x350")
root.config(bg="#1e1e2e")

current_player = "X"
buttons = [""] * 9

# Function to check winner
def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in wins:
        if buttons[a] == buttons[b] == buttons[c] != "":
            return True
    return False

# Button click function
def click(index):
    global current_player
    if buttons[index] == "":
        buttons[index] = current_player
        btn_list[index].config(text=current_player)

        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
        elif "" not in buttons:
            messagebox.showinfo("Game Over", "It's a Draw!")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"

# Reset game
def reset_game():
    global current_player
    current_player = "X"
    for i in range(9):
        buttons[i] = ""
        btn_list[i].config(text="")

# Buttons grid
btn_list = []
for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 20, "bold"),
        width=5,
        height=2,
        bg="#f5c2e7",
        fg="#1e1e2e",
        command=lambda i=i: click(i)
    )
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    btn_list.append(btn)

# Run app
root.mainloop()
