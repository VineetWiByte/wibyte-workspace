# Create Data
import random
incr = 10

N = 10
L = [0 for _ in range(N)]
for kk in range(1, N):
    L[kk] = L[kk-1] + incr + random.randint(-1, 1)*2


L = [10, 20, 30, 40, 50, 60, 70]
print(L)
low = 0
high = N - 1

target = 70


low = 0
high = len(L) - 1
found = False
while L[low] <= target <= L[high]:
	mid = low + ((target - L[low]) * (high - low)) // (L[high] - L[low])
	print(f'low = {low}, high = {high}, mid = {mid}')
	print(f'L[low] = {L[low]}, L[high] = {L[high]}, L[mid] = {L[mid]}')
	input()
	if L[mid] == target:
		found = True
		break
	elif L[mid] < target: 
		low = mid + 1
	else: 
		high = mid - 1

if found:
	print('Found at ', mid)
else:
	print('not found')

