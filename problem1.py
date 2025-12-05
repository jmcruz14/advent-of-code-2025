import os

start_point = 50
times_at_zero = 0

with open('input1.txt', 'r') as file:
	for line in file:
	  direction = line[0]
	  ticks = int(line[1:])

	  if ticks > 100:
	    floor = ticks // 100
	    ticks = ticks - (floor * 100)

	  if direction == 'L':
	    print("Going left!")
	    start_point -= ticks
	    if start_point == 0:
	      times_at_zero += 1
	    if start_point < 0:
	      start_point = 100 + start_point
	  if direction == 'R':
	    print("Going right!")
	    start_point += ticks
	    if start_point > 99:
	      start_point = start_point - 100
	    if start_point == 0:
	      times_at_zero += 1

print(times_at_zero)

