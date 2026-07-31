"""
Tic Tac Toe - Tkinter Desktop Game
Modern Pink Theme with 7-second turn timer, scoreboard, and win detection.
Pure Python standard library (tkinter only).
"""

import tkinter as tk
from tkinter import messagebox

# ------------------- COLORS / THEME -------------------
BG = "#fff0f5"              # very light pink background
BOARD_BG = "#ffc8dd"        # pink button background
BOARD_ACTIVE_BG = "#ff8fab" # darker pink for active/hover
WIN_BG = "#ff4d6d"          # highlight color for winning cells
X_COLOR = "#c9184a"         # dark pink/red for X
O_COLOR = "#3a86ff"         # blue for O
TITLE_COLOR = "#c9184a"
TEXT_COLOR = "#4a4a4a"

# ------------------- GLOBAL STATE -------------------
board = [""] * 9
buttons = []
current_player = "X"
score_x = 0
score_o = 0
score_draw = 0
timer_seconds = 7
timer_id = None
game_active = True

# ------------------- WINDOW SETUP -------------------
root = tk.Tk()
root.title("Tic Tac Toe")
root.resizable(False, False)
root.configure(bg=BG)

WIN_W, WIN_H = 600, 700
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
pos_x = (screen_w // 2) - (WIN_W // 2)
pos_y = (screen_h // 2) - (WIN_H // 2)
root.geometry(f"{WIN_W}x{WIN_H}+{pos_x}+{pos_y}")


# ------------------- TIMER FUNCTIONS -------------------
def start_timer():
    """Start / restart the 7 second countdown timer."""
    global timer_seconds, timer_id
    stop_timer()
    timer_seconds = 7
    timer_label.config(text=f"⏱ Time Left: {timer_seconds}s")
    tick_timer()


def tick_timer():
    """Countdown loop, called every second."""
    global timer_seconds, timer_id
    if not game_active:
        return
    if timer_seconds <= 0:
        # Time is up - switch turn automatically
        switch_turn()
        start_timer()
        return
    timer_label.config(text=f"⏱ Time Left: {timer_seconds}s")
    timer_seconds -= 1
    timer_id = root.after(1000, tick_timer)


def stop_timer():
    """Cancel any pending timer callback."""
    global timer_id
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None


# ------------------- SCORE FUNCTIONS -------------------
def update_score_label():
    score_label.config(
        text=f"Player X : {score_x}    Player O : {score_o}    Draw : {score_draw}"
    )


def update_score(winner):
    global score_x, score_o
    if winner == "X":
        score_x += 1
    elif winner == "O":
        score_o += 1
    update_score_label()


def update_draw_score():
    global score_draw
    score_draw += 1
    update_score_label()


# ------------------- GAME LOGIC -------------------
WIN_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6)               # diagonals
]


def check_winner():
    """Return list of winning indices if there's a winner, else None."""
    for combo in WIN_COMBOS:
        a, b, c = combo
        if board[a] != "" and board[a] == board[b] == board[c]:
            return combo
    return None


def check_draw():
    return "" not in board


def highlight_winning_cells(combo):
    for idx in combo:
        buttons[idx].config(bg=WIN_BG)


def disable_buttons():
    for btn in buttons:
        btn.config(state="disabled")


def switch_turn():
    """Switch the current player and update the turn label."""
    global current_player
    current_player = "O" if current_player == "X" else "X"
    turn_label.config(text=f"Turn : Player {current_player}")


def on_click(i):
    global current_player, game_active

    if board[i] != "" or not game_active:
        return

    stop_timer()

    board[i] = current_player
    buttons[i].config(
        text=current_player,
        fg=X_COLOR if current_player == "X" else O_COLOR
    )

    winning_combo = check_winner()
    if winning_combo:
        update_score(current_player)
        highlight_winning_cells(winning_combo)
        disable_buttons()
        game_active = False
        messagebox.showinfo("🏆 Winner 🏆", f"Player {current_player} Wins!")
        return

    if check_draw():
        update_draw_score()
        disable_buttons()
        game_active = False
        messagebox.showinfo("🤝 Draw", "Match Drawn")
        return

    switch_turn()
    start_timer()


# ------------------- ROUND / GAME RESET -------------------
def new_round():
    """Clear the board only, keep scores intact."""
    global board, current_player, game_active
    stop_timer()
    board = [""] * 9
    current_player = "X"
    game_active = True

    for btn in buttons:
        btn.config(text="", bg=BOARD_BG, state="normal")

    turn_label.config(text=f"Turn : Player {current_player}")
    start_timer()


def reset_game():
    """Clear board, reset scores, timer, and turn."""
    global score_x, score_o, score_draw
    score_x = 0
    score_o = 0
    score_draw = 0
    update_score_label()
    new_round()


# ------------------- UI BUILD -------------------

# ---- Title ----
tk.Label(
    root,
    text="TIC TAC TOE 🎮",
    font=("Comic Sans MS", 24, "bold"),
    fg=TITLE_COLOR,
    bg=BG
).pack(pady=10)

# ---- Scoreboard ----
score_label = tk.Label(
    root,
    text="Player X : 0    Player O : 0    Draw : 0",
    font=("Arial", 14, "bold"),
    fg=TEXT_COLOR,
    bg=BG
)
score_label.pack()

# ---- Turn Label ----
turn_label = tk.Label(
    root,
    text=f"Turn : Player {current_player}",
    font=("Arial", 13),
    fg=TEXT_COLOR,
    bg=BG
)
turn_label.pack(pady=(5, 0))

# ---- Timer Label ----
timer_label = tk.Label(
    root,
    text="⏱ Time Left: 7s",
    font=("Arial", 12, "bold"),
    fg="#c9184a",
    bg=BG
)
timer_label.pack(pady=(5, 15))

# ---- Board Frame ----
board_frame = tk.Frame(root, bg=BG)
board_frame.pack(pady=10)

for i in range(9):
    btn = tk.Button(
        board_frame,
        text="",
        font=("Arial", 32, "bold"),
        width=4,
        height=2,
        bg=BOARD_BG,
        activebackground=BOARD_ACTIVE_BG,
        relief="flat",
        bd=2,
        highlightbackground="#ff8fab",
        highlightthickness=2,
        command=lambda i=i: on_click(i)
    )
    row, col = divmod(i, 3)
    btn.grid(row=row, column=col, padx=6, pady=6)
    buttons.append(btn)

# ---- Control Buttons Frame ----
control_frame = tk.Frame(root, bg=BG)
control_frame.pack(pady=25)

tk.Button(
    control_frame,
    text="📋 New Round",
    font=("Arial", 12, "bold"),
    bg="#ffc8dd",
    command=new_round
).grid(row=0, column=0, padx=10)

tk.Button(
    control_frame,
    text="❌ Reset Game",
    font=("Arial", 12, "bold"),
    bg="#ffb703",
    command=reset_game
).grid(row=0, column=1, padx=10)

# ------------------- START -------------------
start_timer()
root.mainloop()