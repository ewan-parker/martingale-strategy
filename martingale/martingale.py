import random

def play_n_hands(num_hands=100):
    bankroll = 1000
    base_bet = 1
    bet = base_bet

    for _ in range(num_hands):

        if bankroll <= 0:
            return 0

        if bet > bankroll:
            return bankroll

        if random.random() < 0.50:
            bankroll += bet
            bet = base_bet
        else:
            bankroll -= bet
            bet *= 2

    return bankroll

results = [play_n_hands() for _ in range(10_000)]

avg = sum(results) / len(results)
busts = sum(1 for r in results if r == 0)

print("Average bankroll:", avg)
print("Bust rate:", busts / len(results))