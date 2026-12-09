piles = [30 ,11 ,23 , 4 ,20]


low = 1
high = max(piles)
Hneeded = 5

def time_taken(k): 
    # Time taken to finish all piles if the rate is k/hr. 
    time_taken = 0
    for pile in piles: 
        time_taken += (pile + k - 1)//k
    return time_taken


# The smallest rate so that we can finish bananas in h hours. 

while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}, {time_taken(mid)}')    
    if time_taken(mid) <= Hneeded:
        loc = mid
        high = mid - 1
    else: 
        low = mid + 1

print(loc, time_taken(loc))