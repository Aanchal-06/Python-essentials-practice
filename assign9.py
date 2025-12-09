wins = 0
losses = 0

while True:
    result = input("Enter game result (win/lose/stop): ").lower()
    if result == "stop":
        break
    elif result == "win":
        wins += 1
    elif result == "lose":
        losses += 1
    else:
        print("Invalid input, please enter 'win', 'lose', or 'stop'.")

print("Total wins:", wins)
print("Total losses:", losses)