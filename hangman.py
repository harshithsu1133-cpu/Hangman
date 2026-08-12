import tkinter as tk
import random

# =========================================================
# GAME DATA
# =========================================================

WORDS = [
    "python",
    "computer",
    "developer",
    "keyboard",
    "software",
    "internet",
    "technology",
    "programming",
    "electronics",
    "microcontroller"
]

MAX_LIVES = 6

secret_word = ""
guessed_letters = set()
wrong_guesses = 0
score = 0


# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()
root.title("HANGMAN - Word Challenge")
root.attributes("-fullscreen", True)
root.configure(bg="#0b1120")

# Exit fullscreen with ESC
root.bind(
    "<Escape>",
    lambda event: root.attributes("-fullscreen", False)
)


# =========================================================
# FUNCTIONS
# =========================================================

def start_game():

    global secret_word
    global guessed_letters
    global wrong_guesses

    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    result_label.config(
        text="GUESS THE WORD",
        fg="#38bdf8"
    )

    for button in letter_buttons.values():
        button.config(
            state="normal",
            bg="#1e293b"
        )

    update_game()


def guess_letter(letter):

    global wrong_guesses
    global score

    if letter in guessed_letters:
        return

    guessed_letters.add(letter)

    # Correct
    if letter in secret_word:

        score += 10

        result_label.config(
            text="✓ CORRECT!",
            fg="#22c55e"
        )

    # Wrong
    else:

        wrong_guesses += 1
        score = max(0, score - 5)

        result_label.config(
            text="✗ WRONG!",
            fg="#ef4444"
        )

    letter_buttons[letter].config(
        state="disabled",
        bg="#334155"
    )

    update_game()

    # WIN
    if all(letter in guessed_letters for letter in secret_word):

        result_label.config(
            text="🎉 YOU WON!",
            fg="#22c55e"
        )

        disable_buttons()

    # LOSE
    elif wrong_guesses >= MAX_LIVES:

        result_label.config(
            text="💀 GAME OVER!",
            fg="#ef4444"
        )

        word_label.config(
            text="  ".join(secret_word.upper())
        )

        disable_buttons()


def update_game():

    display = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display += letter.upper() + "  "

        else:
            display += "_  "

    word_label.config(
        text=display
    )

    lives = MAX_LIVES - wrong_guesses

    lives_label.config(
        text=f"❤️  LIVES: {lives}"
    )

    score_label.config(
        text=f"🏆 SCORE: {score}"
    )

    draw_hangman()


def disable_buttons():

    for button in letter_buttons.values():
        button.config(state="disabled")


# =========================================================
# HANGMAN DRAWING
# =========================================================

def draw_hangman():

    canvas.delete("all")

    # Base
    canvas.create_line(
        80, 360,
        300, 360,
        fill="#94a3b8",
        width=6
    )

    # Pole
    canvas.create_line(
        130, 360,
        130, 70,
        fill="#94a3b8",
        width=6
    )

    # Top
    canvas.create_line(
        130, 70,
        270, 70,
        fill="#94a3b8",
        width=6
    )

    # Rope
    canvas.create_line(
        270, 70,
        270, 120,
        fill="#94a3b8",
        width=6
    )

    # Head
    if wrong_guesses >= 1:

        canvas.create_oval(
            230, 120,
            310, 200,
            outline="#ef4444",
            width=5
        )

    # Body
    if wrong_guesses >= 2:

        canvas.create_line(
            270, 200,
            270, 280,
            fill="#ef4444",
            width=5
        )

    # Left arm
    if wrong_guesses >= 3:

        canvas.create_line(
            270, 220,
            220, 260,
            fill="#ef4444",
            width=5
        )

    # Right arm
    if wrong_guesses >= 4:

        canvas.create_line(
            270, 220,
            320, 260,
            fill="#ef4444",
            width=5
        )

    # Left leg
    if wrong_guesses >= 5:

        canvas.create_line(
            270, 280,
            225, 340,
            fill="#ef4444",
            width=5
        )

    # Right leg
    if wrong_guesses >= 6:

        canvas.create_line(
            270, 280,
            315, 340,
            fill="#ef4444",
            width=5
        )


# =========================================================
# HEADER
# =========================================================

header = tk.Frame(
    root,
    bg="#111827"
)

header.pack(
    fill="x",
    pady=(0, 15)
)


title = tk.Label(
    header,
    text="🎮  H A N G M A N",
    font=("Arial", 38, "bold"),
    bg="#111827",
    fg="#38bdf8"
)

title.pack(pady=(25, 5))


subtitle = tk.Label(
    header,
    text="THE ULTIMATE WORD CHALLENGE",
    font=("Arial", 12, "bold"),
    bg="#111827",
    fg="#64748b"
)

subtitle.pack(pady=(0, 20))


# =========================================================
# INFORMATION BAR
# =========================================================

info = tk.Frame(
    root,
    bg="#0b1120"
)

info.pack(pady=10)


score_label = tk.Label(
    info,
    text="🏆 SCORE: 0",
    font=("Arial", 16, "bold"),
    bg="#0b1120",
    fg="#facc15"
)

score_label.pack(
    side="left",
    padx=50
)


lives_label = tk.Label(
    info,
    text="❤️ LIVES: 6",
    font=("Arial", 16, "bold"),
    bg="#0b1120",
    fg="#ef4444"
)

lives_label.pack(
    side="left",
    padx=50
)


# =========================================================
# MAIN CONTENT
# =========================================================

main_frame = tk.Frame(
    root,
    bg="#0b1120"
)

main_frame.pack(
    pady=15
)


# =========================================================
# LEFT SIDE - HANGMAN
# =========================================================

hangman_frame = tk.Frame(
    main_frame,
    bg="#111827",
    highlightbackground="#1e3a5f",
    highlightthickness=2,
    width=500,
    height=500
)

hangman_frame.pack(
    side="left",
    padx=20
)

hangman_frame.pack_propagate(False)


hangman_title = tk.Label(
    hangman_frame,
    text="HANGMAN",
    font=("Arial", 18, "bold"),
    bg="#111827",
    fg="#94a3b8"
)

hangman_title.pack(
    pady=15
)


canvas = tk.Canvas(
    hangman_frame,
    width=400,
    height=400,
    bg="#111827",
    highlightthickness=0
)

canvas.pack()


# =========================================================
# RIGHT SIDE
# =========================================================

game_frame = tk.Frame(
    main_frame,
    bg="#111827",
    highlightbackground="#1e3a5f",
    highlightthickness=2,
    width=650,
    height=500
)

game_frame.pack(
    side="left",
    padx=20
)

game_frame.pack_propagate(False)


# =========================================================
# SECRET WORD
# =========================================================

word_title = tk.Label(
    game_frame,
    text="SECRET WORD",
    font=("Arial", 15, "bold"),
    bg="#111827",
    fg="#64748b"
)

word_title.pack(
    pady=(25, 5)
)


word_label = tk.Label(
    game_frame,
    text="_ _ _ _ _",
    font=("Arial", 34, "bold"),
    bg="#111827",
    fg="white"
)

word_label.pack(
    pady=15
)


# =========================================================
# RESULT
# =========================================================

result_label = tk.Label(
    game_frame,
    text="GUESS THE WORD",
    font=("Arial", 18, "bold"),
    bg="#111827",
    fg="#38bdf8"
)

result_label.pack(
    pady=10
)


# =========================================================
# KEYBOARD
# =========================================================

keyboard_title = tk.Label(
    game_frame,
    text="CHOOSE A LETTER",
    font=("Arial", 13, "bold"),
    bg="#111827",
    fg="#64748b"
)

keyboard_title.pack(
    pady=(15, 8)
)


keyboard = tk.Frame(
    game_frame,
    bg="#111827"
)

keyboard.pack()


letter_buttons = {}

alphabet = "abcdefghijklmnopqrstuvwxyz"


for i, letter in enumerate(alphabet):

    button = tk.Button(
        keyboard,
        text=letter.upper(),
        font=("Arial", 11, "bold"),
        width=4,
        height=2,
        bg="#1e293b",
        fg="white",
        activebackground="#38bdf8",
        activeforeground="#0f172a",
        relief="flat",
        command=lambda l=letter: guess_letter(l)
    )

    row = i // 7
    column = i % 7

    button.grid(
        row=row,
        column=column,
        padx=3,
        pady=3
    )

    letter_buttons[letter] = button


# =========================================================
# NEW GAME
# =========================================================

new_game_button = tk.Button(
    game_frame,
    text="🔄  NEW GAME",
    font=("Arial", 14, "bold"),
    width=20,
    height=2,
    bg="#2563eb",
    fg="white",
    activebackground="#3b82f6",
    relief="flat",
    command=start_game
)

new_game_button.pack(
    pady=20
)


# =========================================================
# FOOTER
# =========================================================

footer = tk.Label(
    root,
    text="Press ESC to exit fullscreen",
    font=("Arial", 10),
    bg="#0b1120",
    fg="#475569"
)

footer.pack(
    side="bottom",
    pady=10
)


# =========================================================
# START
# =========================================================

start_game()

root.mainloop()
