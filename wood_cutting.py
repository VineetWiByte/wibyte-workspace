M = [20, 15, 10, 17]
heights = [4, 42, 40, 26, 46]

# How many rows we can form. 

# The largest integer n so that (n)(n + 1)/2 <= Ncoins
low = 0
high = max(heights)
Hneeded = 20

def wood_collected(H): 
    # The length of the wood collected if height is H
    collected = 0
    for log in heights: 
        collected += max(0, log - H)
    return collected


# The largest height so that we can collect the given amount of wood. 

while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}, {wood_collected(mid)}')    
    if wood_collected(mid) >= Hneeded:
        loc = mid
        low = mid + 1
    else: 
        high = mid - 1

print(loc, wood_collected(loc))