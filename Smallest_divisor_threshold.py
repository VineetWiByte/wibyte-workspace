import math
L = [1, 2, 5, 9]

# Smallest number so that after dividing, 
# sum is less than or equal to threshold

X = 5

low = 1
high = max(L)

def find_sum(n): 
    s = 0
    for x in L: 
        s += math.ceil(x/n)

    return s



while low <= high:
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}, find_sum(mid) = {find_sum(mid)}')
    # For a given mid, find the sum (ceil)
    if find_sum(mid) >= X: 
        loc = mid
        low = mid + 1
    else: 
        high = mid - 1

print(loc, find_sum(loc))


