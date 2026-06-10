import random

def martingale_session(bankroll=1000, base_bet=1, table_limit=10000)
    bet = base_bet

    while True:
        if bet > bankroll or bet > table_limit:
            print("Bust!")

        if random.random() > 0.5:      # win
            bankroll += bet
            return True
        
        else:                          # loss
            bankroll -= bet
            bet *= 2 # The Martingale  
    
            