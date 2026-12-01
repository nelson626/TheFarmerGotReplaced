# sunflower parallel file 
import f1

# main loop for each thread
def sunflower_loop(row_id):
	# move to where we want to be 
	f1.move_to_opt(0, row_id)
	# start the loop
	while True:
		# plant sunflowers and create dictionary for column_ids of each sunflower
		sun_list = {}
		for i in range(7, 16):
			sun_list[i] = []
		for i in range(get_world_size()):
			f1.plant_sunflower_standard()
			while get_water() < .7:
				use_item(Items.Water)
			if(measure() > 12):
				use_item(Items.Fertilizer)
			sun_list[measure()].append(get_pos_x())
			move(West)
		# move backwards through the list starting at 15
		for i in range (15, 6, -1):
			for j in sun_list[i]:
				f1.move_to_opt(j, row_id)
				harvest()

# init_sun --> returns dictionary 
def init_sun(row_id):
	# move to where we want to be 
	f1.move_to_opt(0, row_id)
	# plant sunflowers and create dictionary for column_ids of each sunflower
	sun_list = {}
	for i in range(7, 16):
		sun_list[i] = []
	for i in range(get_world_size()):
		f1.plant_sunflower_standard()
		while get_water() < .7:
			use_item(Items.Water)
		if(measure() > 14):
			use_item(Items.Fertilizer)
		sun_list[measure()].append(get_pos_x())
		move(East)
	return sun_list
	
def harvest_sun(row_id, sun_list):
	# move backwards through the list starting at 15
	for i in range (15, 6, -1):
		for j in sun_list[i]:
			f1.move_to_opt(j, row_id)
			harvest()


# all going to be one function that's a continuous loop
if __name__ == '__main__':
	# clear the farm 
	clear()
	while True:
		# initalize drones and give them a row
		drone_list = []
		# list of dictionaries
		dict_list = []
		for i in range(1, get_world_size()):
			cur_drone = spawn_drone(init_sun, i)
			drone_list.append(cur_drone)
		dict_list.append(init_sun(0))
		# collect all the dictionaries from the init function
		for i in range (0, get_world_size() -1):
			dict_list.append(wait_for(drone_list[i]))
		# harvest all the sunflowers and reinit drone list
		drone_list = []
		for i in range(1, get_world_size()):
			cur_drone = spawn_drone(harvest_sun, i, dict_list[i])
			drone_list.append(cur_drone)
		harvest_sun(0, dict_list[i])
		for i in range(0, get_world_size() -1):
			wait_for(drone_list[i])