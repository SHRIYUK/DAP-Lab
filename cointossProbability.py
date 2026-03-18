import random

def run_experiment():
    while True:
        try:
            n = int(input("Enter the number of coin tosses: "))
            if n > 0:
                break
            else:
                print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    heads = 0
    tails = 0

    for _ in range(n):
        if random.choice(['Heads', 'Tails']) == 'Heads':
            heads += 1
        else:
            tails += 1

    prob_heads = heads / n
    prob_tails = tails / n

    print(f"\n--- Results for {n} Tosses ---")
    print(f"Heads: {heads} times")
    print(f"Tails: {tails} times")
    print(f"Probability of Heads: {prob_heads:.4f} ({prob_heads*100:.2f}%)")
    print(f"Probability of Tails: {prob_tails:.4f} ({prob_tails*100:.2f}%)")

run_experiment()