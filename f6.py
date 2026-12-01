import f1

# balanced farm using a list that allows us to configure what our farm is going to be
# establishing the side_length
side_length = get_world_size()
# clearing and reseting our drone
clear()
# list of plant type functions to pass into plant_col
function = []
# what we want in our farm needs to be a list that stores what we want in each column
for i in range(3):
	function.append(f1.plant_grass_standard)
for plant in range(3, side_length):
	if plant % 3 == 0:
		function.append(f1.plant_bush_standard)
	if plant % 3 == 1:
		function.append(f1.plant_bush_standard)
	if plant % 3 == 2: 
		function.append(f1.plant_carrot_standard)

# now we can get to planting
while True:
	x = 0
	first_half = True
	while x < side_length:
		if(x % 2 == 0):
			direction = North
		else:
			direction = South
		f1.plant_col(function[x], side_length, direction)
		if(first_half and x == 2):
			first_half = False
			f1.move_to(0,0)
			x = 0
		else:
			move(East)
			x = x + 1
		
	
	