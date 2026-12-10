n = int(input())
arr = [int(i) for i in input().split()]

res = 0
for i in range(1, n):
    cost = max(0, arr[i-1] - arr[i])
    res = res + cost
    arr[i] = arr[i] + cost

print(res)
        