import tkinter as tk
import random
# Main window
window = tk.Tk()
window.title("Rock-Paper-Scissors Game")
window.geometry("400x550")
window.resizable(False, False)
choices = ["rock", "paper", "scissors"]
player_points = 0
computer_points = 0
round_limit = 5
player_name = "Player"
# Functions
def start_game():
    global player_name, round_limit, player_points, computer_points
    player_name = name_entry.get() or "Player"
    selected = rounds_var.get()
    round_limit = int(selected) if selected else 5
    player_points = 0
    computer_points = 0
    update_score()
    name_entry.config(state='disabled')
    rock_button.config(state='normal')
    paper_button.config(state='normal')
    scissors_button.config(state='normal')
    reset_button.config(state='normal')
    reset_round_button.config(state='normal')
    result_label.config(text="")
    player_choice_label.config(text=player_name)
    computer_choice_label.config(text="Computer")
    winner_label.config(text="")
def update_score():
    player_score_label.config(text=f"{player_name} Score: {player_points}")
    computer_score_label.config(text=f"Computer Score: {computer_points}")
def reset_round():
    if player_points >= round_limit or computer_points >= round_limit:
        result_label.config(text="Game is over. Click Reset Scores to play again.")
        return
    player_choice_label.config(text=player_name)
    computer_choice_label.config(text="Computer")
    result_label.config(text="")
    rock_button.config(state='normal')
    paper_button.config(state='normal')
    scissors_button.config(state='normal')
    winner_label.config(text="")
def reset_scores():
    global player_points, computer_points
    player_points = 0
    computer_points = 0
    update_score()
    reset_round()
    winner_label.config(text="")
    name_entry.config(state='normal')
    reset_round_button.config(state='normal')
def make_move(player_choice):
    global player_points, computer_points
    computer_choice = random.choice(choices)
    player_choice_label.config(text=player_choice.capitalize())
    computer_choice_label.config(text=computer_choice.capitalize())
    if player_choice == computer_choice:
        result = "It's a Tie!"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        result = f"{player_name} Wins"
        player_points += 1
    else:
        result = "Computer Wins"
        computer_points += 1
    result_label.config(text=result)
    update_score()
    # Disable buttons after move
    rock_button.config(state='disabled')
    paper_button.config(state='disabled')
    scissors_button.config(state='disabled')
    # Check if game is over
    if player_points == round_limit or computer_points == round_limit:
        winner = f"{player_name} Wins the Game!" if player_points > computer_points else "Computer Wins the Game!"
        winner_label.config(text=winner)
        rock_button.config(state='disabled')
        paper_button.config(state='disabled')
        scissors_button.config(state='disabled')
        reset_round_button.config(state='disabled')
        result_label.config(text=result + "\nGame Over!")
# Player name input
tk.Label(window, text="Enter your name:", font=("Arial", 10)).pack()
name_entry = tk.Entry(window, font=("Arial", 10))
name_entry.pack(pady=5)
# Round selection
tk.Label(window, text="Play Mode: (Best of)", font=("Arial", 10)).pack()
rounds_var = tk.StringVar(value="5")
tk.OptionMenu(window, rounds_var, "3", "5").pack(pady=5)
tk.Button(window, text="Start Game", command=start_game, bg="green", fg="white").pack(pady=10)
# Score display
score_frame = tk.Frame(window)
score_frame.pack(pady=10)
player_score_label = tk.Label(score_frame, text="Player Score: 0", font=("Arial", 10))
computer_score_label = tk.Label(score_frame, text="Computer Score: 0", font=("Arial", 10))
player_score_label.pack(side="left", padx=20)
computer_score_label.pack(side="left", padx=20)
# Choice display
choice_frame = tk.Frame(window)
choice_frame.pack()
player_choice_label = tk.Label(choice_frame, text="Player", font=("Arial", 12))
vs_label = tk.Label(choice_frame, text="vs", font=("Consolas", 12))
computer_choice_label = tk.Label(choice_frame, text="Computer", font=("Arial", 12))
player_choice_label.pack(side="left", padx=10)
vs_label.pack(side="left", padx=10)
computer_choice_label.pack(side="left", padx=10)
# Result label
result_label = tk.Label(window, text="", font=("Consolas", 12), width=20, height=2, bg="white", relief="solid", bd=2)
result_label.pack(pady=10)
# Winner label
winner_label = tk.Label(window, text="", font=("Arial", 12, "bold"), fg="purple")
winner_label.pack(pady=5)
# Buttons
button_frame = tk.Frame(window)
button_frame.pack()
rock_button = tk.Button(button_frame, text="Rock", bg="light blue", width=10, font=10, state='disabled', command=lambda: make_move("rock"))
paper_button = tk.Button(button_frame, text="Paper", bg="light blue", width=10, font=10, state='disabled', command=lambda: make_move("paper"))
scissors_button = tk.Button(button_frame, text="Scissors", bg="light blue", width=10, font=10, state='disabled', command=lambda: make_move("scissors"))
rock_button.pack(side="left", padx=10)
paper_button.pack(side="left", padx=10)
scissors_button.pack(side="left", padx=10)
# Reset buttons
reset_round_button = tk.Button(window, text="Reset Round", command=reset_round, bg="light grey", state='disabled')
reset_round_button.pack(pady=5)
reset_button = tk.Button(window, text="Reset Scores", command=reset_scores, bg="orange", fg="black", state='disabled')
reset_button.pack(pady=5)
# Start window loop
window.mainloop()