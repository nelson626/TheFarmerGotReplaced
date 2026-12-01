# this file will hold some basic functions we will want to call for f0. 
# f0

# helper function for plant_area that moves us back to the beginning of an area
def move_to(x, y):
	diff = [x - get_pos_x(), y - get_pos_y()]
	direction = [North, North]
	if(diff[0] > 0):
		direction[0] = East
	elif(diff[0] < 0):
		direction[0] = West
		diff[0] = diff[0] * -1
	if(diff[1] > 0):
		direction[1] = North
	elif(diff[1] < 0):
		direction[1] = South
		diff[1] = diff[1] * -1
	for i in range(diff[0]):
		move(direction[0])
	for i in range(diff[1]):
		move(direction[1])

def move_to_opt(x, y):
	size = get_world_size()
	dx = x - get_pos_x()
	dy = y - get_pos_y()

	# Go the other way around if it's shorter
	if dx > size // 2:
		dx -= size
	elif dx < -size // 2:
		dx += size
	if dy > size // 2:
		dy -= size
	elif dy < -size // 2:
		dy += size

	if dx > 0:
		for i in range(dx):
			move(East)
	else:
		for i in range(-dx):
			move(West)
	if dy > 0:
		for i in range(dy):
			move(North)
	else:
		for i in range(-dy):
			move(South)
			

def move_to_opt_tuple(tuple):
	size = get_world_size()
	dx = tuple[0] - get_pos_x()
	dy = tuple[1] - get_pos_y()

	# Go the other way around if it's shorter
	if dx > size // 2:
		dx -= size
	elif dx < -size // 2:
		dx += size
	if dy > size // 2:
		dy -= size
	elif dy < -size // 2:
		dy += size

	if dx > 0:
		for i in range(dx):
			move(East)
	else:
		for i in range(-dx):
			move(West)
	if dy > 0:
		for i in range(dy):
			move(North)
	else:
		for i in range(-dy):
			move(South)

def plant_carrot_standard():
	# if we can harvest, harvest and plant new carrots
	harvest()
		# make sure ground type is correct
	if(get_ground_type() != Grounds.Soil):
		till()
		# plant crop
	plant(Entities.carrot)
	# if we can't harvest do nothing
	

def plant_sunflower_standard():
	# if we can harvest, harvest and plant new carrots
	harvest()
		# make sure ground type is correct
	if(get_ground_type() != Grounds.Soil):
		till()
		# plant crop
	plant(Entities.Sunflower)
	# if we can't harvest do nothing
		
def plant_bush_standard():
		harvest()
		plant(Entities.bush)
		
def plant_tree_standard():
		harvest()
		plant(Entities.tree)
		
def plant_grass_standard():
		harvest()
		if(get_ground_type() != Grounds.Grassland):
			till()
			
def plant_pumpkin_standard():
	harvest()
	if(get_ground_type() != Grounds.Soil):
		till()
	plant(Entities.pumpkin)
	
def plant_cactus_standard():
		harvest()
		if(get_ground_type() != Grounds.Soil):
			till()
		plant(Entities.Cactus)

# def plant_sunflower_standard():
	
			
# this function will plant an area of your choosing based on an entity you pass in
def plant_col(func, y_size, direction):
	for y in range(y_size):
		func()
		# move in the direction of the column unless you are the last plant in a row
		if(y != y_size -1):
			move(direction)
		
# this function will plant an area of your choosing based on an entity you pass in
def plant_col_wheat(func, y_size, direction):
	# if we are doing wheat do the loop twice
	iterations = 1
	if(func == plant_grass_standard):
		iterations = 1
	# get starting position to go back to 
	for i in range(iterations):
		for y in range(y_size):
			func()
			# move in the direction of the column unless you are the last plant in a row
			if(y != y_size -1):
				move(direction)
		# switch directions 
		if(direction == North):
			direction = South
		else:
			direction = North
			
# variant of plant column that will plant a sunflower based on random num generator
def plant_col_wheat_sun(func, y_size, direction, sun_bool = False):
	# if we are doing wheat do the loop twice
	iterations = 1
	if(func == plant_grass_standard):
		iterations = 3
	# get starting position to go back to 
	for i in range(iterations):
		for y in range(y_size):
			func()
			# move in the direction of the column unless you are the last plant in a row
			if(y != y_size -1):
				move(direction)
		# switch directions 
		if(direction == North):
			direction = South
		else:
			direction = North
				
