import random
import matplotlib.pyplot as plt

def play(num_hands=100):
    bankroll = 1000
    base_bet = 5
    bet = base_bet

    history = [bankroll]

    for _ in range(num_hands):

        if bankroll <= 0:
            break

        if bet > bankroll:
            break

        if random.random() < 0.50:
            bankroll += bet
            bet = base_bet
        else:
            bankroll -= bet
            bet *= 2

        history.append(bankroll)

    return history

num_players = 20
for _ in range(num_players):  # 20 simulations
    path = play()
    plt.plot(path, alpha=0.6)

plt.xlabel("Hand Number")
plt.ylabel("Bankroll")
plt.title(f"Martingale Bankroll Over Time, {num_players} players")
plt.show()