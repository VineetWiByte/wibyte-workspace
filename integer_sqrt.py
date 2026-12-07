X = 20121

low = 0
high = X


# Largest integer for which sq(number) <= X
# Smallest integer for which sq(number) > X

while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}')
    if mid * mid > X:
        loc = mid
        high = mid - 1
    else: 
        low = mid + 1
        
print(loc, loc*loc)


X = 20121

low = 0
high = X


