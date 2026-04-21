import random
import time

# Create symbols (8 pairs)
symbols = ["A", "B", "C", "D", "E", "F", "G", "H"] * 2
random.shuffle(symbols)

# Game settings
revealed = ["*"] * 16
matched = [False] * 16
start_time = time.time()
time_limit = 60  # seconds

def display_board():
    print("\nBoard:")
    for i in range(16):
        print(f"{revealed[i]:2}", end=" ")
        if (i + 1) % 4 == 0:
            print()
    print("\nPositions:")
    for i in range(16):
        print(f"{i:2}", end=" ")
        if (i + 1) % 4 == 0:
            print()

while True:
    # Check time limit
    elapsed = time.time() - start_time
    remaining = int(time_limit - elapsed)
    if remaining <= 0:
        print("\n⏰ Time's Up! Game Over!")
        break

    print(f"\nTime Left: {remaining} seconds")
    display_board()

    try:
        pos1 = int(input("Enter first position (0-15): "))
        pos2 = int(input("Enter second position (0-15): "))

        if pos1 == pos2 or matched[pos1] or matched[pos2]:
            print("Invalid choice! Try again.")
            continue

        revealed[pos1] = symbols[pos1]
        revealed[pos2] = symbols[pos2]
        display_board()

        if symbols[pos1] == symbols[pos2]:
            print("✅ Match Found!")
            matched[pos1] = True
            matched[pos2] = True
        else:
            print("❌ Not a match!")
            time.sleep(2)
            revealed[pos1] = "*"
            revealed[pos2] = "*"

        # Check win condition
        if all(matched):
            print("\n🎉 Congratulations! You Won!")
            break

    except:
        print("Invalid input! Enter numbers between 0 and 15.")
