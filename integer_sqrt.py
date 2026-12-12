X = 500242457

low = 1
high = X

while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}')
    #input()
    if mid * mid <= X:
        loc = mid
        low = mid + 1
    else: 
        high = mid - 1
        
print(loc, loc*loc)









input()




# Largest integer for which sq(number) <= X
# Smallest integer for which sq(number) > X

while low <= high: 
    mid = (low + high)//2
    print(f'low = {low}, high = {high}, mid = {mid}')
    if mid * mid <= X:
        loc = mid
        low = mid + 1
    else: 
        high = mid - 1
        
print(loc, loc*loc)


X = 20121

low = 0
high = X


