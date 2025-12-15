import random
moves = ["rock","paper","scissors"]

print("......WELCOME TO ROCK PAPER SCISSORS GAME.......")

Q = {
    "rock":     {"rock": 0, "paper": 0, "scissors": 0},
    "paper":    {"rock": 0, "paper": 0, "scissors": 0},
    "scissors": {"rock": 0, "paper": 0, "scissors": 0}
}


def reward(user,ai):
    
    if user==ai:
        return 0
    elif user=="rock" and ai=="scissors":
        return 1
    elif user=="paper" and ai=="rock":
         return 1
    elif user=="scissors" and ai=="paper":
         return -1
    else:
        return -1
def q_learning(last_move):
    if last_move is None:
        return random.choice(moves)
    ai_move = max(Q[last_move], key=Q[last_move].get)


    if all(v == 0 for v in Q.values()):
      ai_move = random.choice(moves)
    return ai_move

def Q_update(user,ai,rew):
    Q[user][ai] +=rew



def play_game():
    last_move=None

    while True:
        user = input("\nyour move (rock/paper/scissors or quit):").lower()

        if user=="quit":
            print("AI : Respect your focus!")
            break
        if user not in moves:
            print("invalid move")
            continue

        ai = q_learning(last_move)
        print(f"Ai chose:{ai}")

        rew = reward(user,ai)
        Q_update(user,ai,rew)


        last_move = user

        if rew == 1:
            print("Ai win")
        elif rew == -1:
             print("You win")
        else:
                print("Draw")

play_game()