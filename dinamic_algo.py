# Функція динамічного програмування find_coins_dynamic.
def find_coins_dynamic(amount):
    coin_denominations = [50, 20, 10, 5, 2, 1]
    max_amount = amount + 1
    dp = [max_amount] * (amount + 1)
    dp[0] = 0
    coin_track = [-1] * (amount + 1)

    for coin in coin_denominations:
        for x in range(coin, amount + 1):
            if dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1
                coin_track[x] = coin

    if dp[amount] == max_amount:
        return {}

    coins_used = {}
    while amount > 0:
        coin = coin_track[amount]
        if coin in coins_used:
            coins_used[coin] += 1
        else:
            coins_used[coin] = 1
        amount -= coin

    return coins_used


import time

from greedy_algo import find_coins_greedy
large_amount = 1000
start_greedy = time.time()
find_coins_greedy(large_amount)
end_greedy = time.time()
print(f"Greedy algorithm time for {large_amount}: {end_greedy - start_greedy} seconds")
start_dynamic = time.time()
find_coins_dynamic(large_amount)
end_dynamic = time.time()
print(f"Dynamic programming algorithm time for {large_amount}: {end_dynamic - start_dynamic} seconds")