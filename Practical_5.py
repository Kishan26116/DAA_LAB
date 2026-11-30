import time

n = int(input("Enter number of items: "))
weights = list(map(int, input("Enter weights of items: ").split()))
values = list(map(int, input("Enter values of items: ").split()))
capacity = int(input("Enter knapsack capacity: "))

start = time.time()

dp = [[0 for j in range(capacity + 1)] for i in range(n + 1)]

for i in range(1, n + 1):
    for w in range(capacity + 1):
        if weights[i - 1] <= w:
            dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]],
                            dp[i - 1][w])
        else:
            dp[i][w] = dp[i - 1][w]

end = time.time()

print("Maximum value:", dp[n][capacity])
print("Execution time:", end - start, "seconds")
print("Time Complexity: O(n * W)")
print("Space Complexity: O(n * W)")