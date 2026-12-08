Ncoins = 2000
# How many rows we can form. 

# The largest integer n so that (n)(n + 1)/2 <= Ncoins
low = 1
high = Ncoins

while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}')    
    if mid*(mid+1) <= 2*Ncoins:
        loc = mid
        low = mid + 1
    else: 
        high = mid - 1

print(loc, int(loc*(loc+1)/2))




