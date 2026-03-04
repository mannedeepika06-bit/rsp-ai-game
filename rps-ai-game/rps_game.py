import random
from collections import Counter

choices = ['rock', 'paper', 'scissors']
user_history = []
user_score = 0
computer_score = 0

print("Rock-Paper-Scissors AI Game! Type 'quit' to end.")

while True:
    user_move = input("\nEnter rock, paper, or scissors (or 'quit'): ").lower().strip()
    if user_move == 'quit':
        break
    if user_move not in choices:
        print("Invalid! Try again.")
        continue
    
    user_history.append(user_move)
    
    if len(user_history) > 0:
        predicted = Counter(user_history).most_common(1)[0][0]
        counters = {'rock': 'paper', 'paper': 'scissors', 'scissors': 'rock'}
        computer_move = counters[predicted]
        print(f"AI predicts you'll play {predicted}, so I play {computer_move}")
    else:
        computer_move = random.choice(choices)
    
    print(f"You: {user_move}, Computer: {computer_move}")
    
    if user_move == computer_move:
        print("Tie!")
    elif (user_move == 'rock' and computer_move == 'scissors') or \
         (user_move == 'paper' and computer_move == 'rock') or \
         (user_move == 'scissors' and computer_move == 'paper'):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

print(f"\nFinal Score - You: {user_score}, Computer: {computer_score}")
if user_score > computer_score:
    print("You are the overall winner!")
elif computer_score > user_score:
    print("Computer is the overall winner!")
else:
    print("It's a tie overall!")
