N = int(input())
prices = list(map(int, input().split()))

dropDays = 0
largestDrop = 0

for i in range(1, N):
    dropVal = prices[i - 1] - prices[i]
    
    if prices[i] < prices[i-1]:
        dropDays += 1

    largestDrop = dropVal if dropVal > largestDrop else largestDrop

for i in range(1, N):
    if largestDrop == prices[i - 1] - prices[i]:
        largestDropDay = i + 1

print(dropDays, largestDrop, largestDropDay)