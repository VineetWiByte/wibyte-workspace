M = [20, 15, 10, 17]
# How many rows we can form. 

# The largest integer n so that (n)(n + 1)/2 <= Ncoins
low = 0
high = max(M)
Hneeded = 7

def wood_collected(H): 
    # The length of the wood collected if height is H
    collected = 0
    for logs in M: 
        collected += max(0, logs - H)
    return collected


while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}, {wood_collected(mid)}')    
    if wood_collected(mid) <= Hneeded:
        loc = mid
        high = mid - 1
    else: 
        low = mid + 1

print(loc, wood_collected(loc))