heights = [4, 42, 40, 26, 46, 12, 21, 32, 12]

low = 0
high = max(heights)
Hneeded = 40

def wood_collected(H): 
    # The length of the wood collected if height of the blade is H
    collected = 0
    for tree in heights: 
        collected += max(0, tree - H)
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