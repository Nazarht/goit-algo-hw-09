import logging

coins_set = {50, 25, 10, 5, 2, 1}

logging.basicConfig(level=logging.DEBUG)


def find_coins_greedy(amount):
    # result is a dictionary of coins and their count
    result = {coin: 0 for coin in coins_set}

    # iterate until the amount is 0
    while amount > 0:
        # iterate over the coins set starting from the largest coin
        for coin in sorted(coins_set, reverse=True):
            # if the amount is greater than or equal to the coin
            # subtract the coin from the amount 
            # add the coin to the result 
            # and break the inner loop
            if amount >= coin:
                amount -= coin
                result[coin] += 1
                break
        
    return result


def find_min_coins(amount):
    # result is a dictionary of coins and their count
    result = {coin: 0 for coin in coins_set}
    
    # min_coins_array is an array of the minimum number of coins needed for each amount from 0 to amount
    min_coins_array = [float('inf')] * (amount + 1)
    min_coins_array[0] = 0
    
    # coin_used is an array of the last coin used to make the amount
    coin_used = [0] * (amount + 1)
    coin_used[0] = 0
    
    # fill the min_coins_array and coin_used arrays
    for i in range(1, amount + 1):
        for coin in sorted(coins_set, reverse=True):
            if i >= coin and min_coins_array[i - coin] + 1 < min_coins_array[i]:
                min_coins_array[i] = min(min_coins_array[i], min_coins_array[i - coin] + 1)
                coin_used[i] = coin
                
    # fill the result dictionary for specific amount
    while amount > 0:
        coin = coin_used[amount]
        result[coin] += 1
        amount -= coin
        
    # return the result
    return result

def find_min_coins_memo(amount, min_coins_array = [], coin_used = []):
    # result is a dictionary of coins and their count
    result = {coin: 0 for coin in coins_set}
    
    # get the last calculated amount
    last_calculated_amount = None if len(min_coins_array) - 1 != len(coin_used) - 1 else max(len(min_coins_array) - 1, 0)
    if last_calculated_amount is None:
        raise ValueError("Min coins array and coin used array are not the same length")

    # logging.debug(f"min_coins_array: {min_coins_array}")
    # logging.debug(f"coin_used: {coin_used}")
    
    # if the last calculated amount is less than the amount 
    # we fill the min_coins_array and coin_used arrays with infinity and 0
    # and we calcualte correct values for the new amount
    if last_calculated_amount < amount and last_calculated_amount != 0:
        min_coins_array[last_calculated_amount + 1 : amount] = [float('inf')] * (amount - last_calculated_amount)
        min_coins_array[0] = 0
        coin_used[last_calculated_amount + 1: amount] = [0] * (amount - last_calculated_amount)
    elif last_calculated_amount == 0:
        min_coins_array = [float('inf')] * (amount + 1)
        min_coins_array[0] = 0
        coin_used = [0] * (amount + 1)
    
    # fill the min_coins_array and coin_used arrays
    for i in range(last_calculated_amount + 1, amount + 1):
        for coin in sorted(coins_set, reverse=True):
            if i >= coin and min_coins_array[i - coin] + 1 < min_coins_array[i]:
                min_coins_array[i] = min(min_coins_array[i], min_coins_array[i - coin] + 1)
                coin_used[i] = coin
                
    # fill the result dictionary for specific amount
    while amount > 0:
        coin = coin_used[amount]
        result[coin] += 1
        amount -= coin
        
    # return the result and the updated min_coins_array and coin_used arrays
    return result, min_coins_array, coin_used