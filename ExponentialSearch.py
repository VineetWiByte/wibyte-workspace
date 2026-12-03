import random
import math

Xmax = 100
low = 1
high = Xmax
ncomp = 0
X = random.randint(1, Xmax)




X = 210000


Xlim = 1
ncomp = 0
while X > Xlim: 
    ncomp += 1
    Xlim *= 2

low = Xlim//2
high = Xlim

print(low, high, ncomp+1)

while low <= high: 
    mid = (low + high)//2 
    print(f'low = {low}, high = {high}, mid = {mid}')
    ncomp += 1   
    if mid == X:
        print('found', mid)
        break
    elif mid < X: 
        low = mid + 1
    else: 
        high = mid - 1

print(low, high, X, ncomp+1)


