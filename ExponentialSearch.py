import random
import math

Xmax = 100
low = 1
high = Xmax
X = random.randint(1, Xmax)
X = 1
Xlim = 1

Ncomp = 0
while X > Xlim: 
    Ncomp += 1
    Xlim *= 2

low = int(Xlim/2)
high = Xlim

print(low, high, X)

while low <= high: 
    mid = (low + high)//2
    Ncomp += 1
    print(f'low = {low}, high = {high}, mid = {mid}')
    if mid == X:
        print('found', mid)
        break
    elif mid < X: 
        low = mid + 1
    else: 
        high = mid - 1

print(Ncomp, math.log2(X))


    