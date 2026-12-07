#Q1

N, G = map(int, input().split())
steps = list(map(int, input().split()))

count = 0
for i in steps:
    if i >= G:
        count += 1

print(count , sum(steps))