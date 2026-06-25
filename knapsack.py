# knapsack.py

def knapsack_dp(weights, values, capacity):
    n = len(weights)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(values[i-1] + dp[i-1][w - weights[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]

    w = capacity
    selections = [0] * n
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selections[i-1] = 1
            w -= weights[i-1]
        else:
            selections[i-1] = 0

    max_value = dp[n][capacity]
    return max_value, selections