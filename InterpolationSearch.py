# Create Data
import random
incr = 10

N = 10
L = [0 for _ in range(N)]
for kk in range(1, N):
    L[kk] = L[kk-1] + incr + random.randint(-1, 1)*0

print(L)

low = 0
high = N - 1

target = 5


while low <= high: 
    mid = low + int((target - L[low])/(L[high]- L[low])*(high-low))
    print(f'low = {low}, high = {high}, mid = {mid}')
    input()
    if L[mid] == target:
        print('found', L[mid])
        break
    elif L[mid] < target: 
        low = mid + 1
    else: 
        high = mid - 1 




