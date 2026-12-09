len = int(input())
arr = [int(i) for i in input().split()]

res = (len + 1) * len // 2
for num in arr:
    res = res - num

print(res)
