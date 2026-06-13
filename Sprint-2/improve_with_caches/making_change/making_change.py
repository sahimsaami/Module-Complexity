from typing import List

cache = {}

def ways_to_make_change(total: int) -> int:
    cache.clear()
    coins = [200, 100, 50, 20, 10, 5, 2, 1]
    return ways_to_make_change_helper(total, coins, 0)


def ways_to_make_change_helper(total: int, coins: List[int], coin_index: int) -> int:
    # Base cases
    if total == 0:
        return 1
    if total < 0 or coin_index >= len(coins):
        return 0

    # Check cache using total and the current coin index
    cache_key = (total, coin_index)
    if cache_key in cache:
        return cache[cache_key]

    # Option 1: Use the current coin (subtract value, stay on same coin index)
    # Option 2: Skip the current coin (keep total, move to next coin index)
    ways = (
        ways_to_make_change_helper(total - coins[coin_index], coins, coin_index) +
        ways_to_make_change_helper(total, coins, coin_index + 1)
    )

    cache[cache_key] = ways
    return ways