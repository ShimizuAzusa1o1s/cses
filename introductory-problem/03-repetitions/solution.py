from itertools import groupby


# Solution 1: C-style loop
def sol1(s: str) -> int:
    curr_rep = 1
    max_rep = 1
    prev = s[0]
    for i in range(1, len(s)):
        if s[i] == prev:
            curr_rep = curr_rep + 1
        else:
            max_rep = max(curr_rep, max_rep)
            curr_rep = 1
            prev = s[i]
    return max(curr_rep, max_rep)

# Solution 2: groupby()
def sol2(s: str) -> int:
    groups = [
        (ch, len(list(group)))
        for ch, group in groupby(s)
    ]
    return max(groups, key=lambda x: x[1])[1]


s = input()
print(sol2(s))