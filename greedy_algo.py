# Функція жадібного алгоритму find_coins_greedy. 
def find_coins_greedy(amount):
    coin_denominations = [50, 20, 10, 5, 2, 1]
    coins_used = {}
    
    for coin in coin_denominations:
        if amount >= coin:
            count = amount // coin
            coins_used[coin] = count
            amount -= coin * count
            
    return coins_used

result = find_coins_greedy(113)
print(result)  # Виведе: {50: 2, 10: 1, 2: 1, 1: 1}