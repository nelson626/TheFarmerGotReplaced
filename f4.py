# going to make a poly farm where 1 column is carrots, 1 is bush, and what is wheat
# need to define some variable sizes
columnSize = get_world_size()

# initialize our field -- clear will take us back to (0, 0)
clear()
iteration = 0
while True:
#plant and deal with carrots first
	carrot_i = 0
	while carrot_i < columnSize:
		if(can_harvest()):
			harvest()
			if(get_ground_type() == Grounds.Grassland):
				till()
			plant(Entities.Carrot)
		if(carrot_i != columnSize -1): 
			move(North)
		carrot_i = carrot_i + 1
# now onto the bushes
# first thing we need to do is move to the right
	move(East)
	move(North)
	bush_i = 0
	while bush_i < columnSize:
		if(can_harvest()):
			harvest()
			if(get_ground_type() == Grounds.Soil):
				till()
			plant(Entities.Bush)
		if(bush_i != columnSize -1 ):
			move(North)
		bush_i = bush_i + 1
# now onto the bushes
# first thing we need to do is move to the right
	move(East)
	move(North)
	bush_i = 0
	while bush_i < columnSize:
		if(can_harvest()):
			harvest()
			if(get_ground_type() == Grounds.Soil):
				till()
			plant(Entities.Bush)
		if(bush_i != columnSize -1 ):
			move(North)
		bush_i = bush_i + 1
# now onto the bushes
# first thing we need to do is move to the right
	move(East)
	move(North)
	bush_i = 0
	while bush_i < columnSize:
		if(can_harvest()):
			harvest()
			if(get_ground_type() == Grounds.Soil):
				till()
			plant(Entities.Bush)
		if(bush_i != columnSize -1 ):
			move(North)
		bush_i = bush_i + 1
# first thing we need to do is move to the right
	move(East)
	move(North)
	bush_i = 0
	while bush_i < columnSize:
		if(can_harvest()):
			harvest()
			if(get_ground_type() == Grounds.Soil):
				till()
			plant(Entities.Bush)
		if(bush_i != columnSize -1 ):
			move(North)
		bush_i = bush_i + 1
# now the grass
	move(East)
	move(North)
	grass_i = 0
	while grass_i < columnSize:
		if(can_harvest()):
			harvest()
			if(get_ground_type() == Grounds.Soil):
				till()
		if(grass_i != columnSize -1):
			move(North)
		grass_i = grass_i + 1
# now that we are done need to get our drone back to the start
	move(North)
	move(East)
	iteration = iteration + 1
