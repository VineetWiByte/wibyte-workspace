r_seg_list = [40, 50, 10]
rspeed = [75, 35, 45]
r_seg_list = [100]
rspeed = [20]

b_seg_list = [40, 20, 40]
bspeed = [76, 30, 40]

# The cirtical events are segment starts
# Initialize both to start
r_seg_start = 0
b_seg_start = 0
r_seg_end = 0
b_seg_end = 0


bi,ri = 0, 0
r_next = r_seg_list[ri]
r_speed = rspeed[ri]
ri = 1
b_next = 0
overspeed = 0

while r_next < 100 or b_next < 100: 
    print('b', b_next, 'r', r_next)
    if b_next < r_next: 
        b_speed = bspeed[bi]
        #print(b_next, 'b_speed', b_speed)
        overspeed = max(0, b_speed - r_speed, overspeed)
        #print(b_next, 'Over the speed limit', max(0, b_speed - r_speed))
        b_next = b_next + b_seg_list[bi]
        bi += 1
    else:
        r_speed = rspeed[ri]
        #print(r_next, 'r_speed', r_speed)
        r_next = r_next + r_seg_list[ri]
        ri += 1

print(overspeed)

# Start with road event. 
# Update r_next (if r_next < 100)
# Update speed_limit. 
