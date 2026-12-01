# new version of main function that loops over wheat rows multiple times but not other plants

import f1

# balanced farm using a list that allows us to configure what our farm is going to be
# establishing the side_length
side_length = get_world_size()
# clearing and reseting our drone
clear()
# list of plant type functions to pass into plant_col
function = []
# what we want in our farm needs to be a list that stores what we want in each column
for plant in range(side_length):
	if plant % 4 == 0:
		function.append(f1.plant_grass_standard)
	if plant % 4 == 1:
		function.append(f1.plant_bush_standard)
	if plant % 4 == 2: 
		function.append(f1.plant_carrot_standard)
	if plant % 4 == 3:
		function.append(f1.plant_sunflower_standard)

# now we can get to planting
while True:
	for x in range(side_length):
		if(x % 2 == 0):
			direction = North
		else:
			direction = South
		f1.plant_col_wheat(function[x], side_length, direction)
		move(East)
	
	