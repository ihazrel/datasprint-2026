# Q4
import math
N = int(input())

total_fee = 0

for i in range(N):
    curr_fee = 0
    entry, exit = input().split()

    ent_hour, ent_minute = map(int, entry.split(":"))
    ext_hour, ext_minute = map(int, exit.split(":"))

    ent_minute += (ent_hour * 60)
    ext_minute += (ext_hour * 60)

    stay_duration = ext_minute - ent_minute

    if stay_duration <= 15:
        curr_fee = 0

    else:
        curr_fee = 3
        stay_duration = max(stay_duration - 60, 0)

        
        if stay_duration > 0:
            curr_fee += (1 * max(math.ceil((stay_duration / 60)), 0))

    curr_fee = min(10, curr_fee)
    total_fee += curr_fee

    print(curr_fee)
print(total_fee)