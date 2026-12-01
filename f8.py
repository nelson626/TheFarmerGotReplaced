# pumpkin parallel 

#imports 
import f1

# opposite direction dictionary 
#opposite = {North: South, South:North}
#if(get_pos_y() == 0 or get_pos_y() == get_world_size() - 1):
			#current_dir_dir=opposite[current_dir]

def sun_chance():
	harvest()
	if(get_ground_type() != Grounds.Soil):
		till()
	chance = random() * 3 // 1
	if(chance == 1):
		plant(Entities.Sunflower)
		use_item(Items.Fertilizer)
		use_item(Items.Water)
	else:
		plant(Entities.Pumpkin)

# move to column then make the pumpkin
def pumpkin_column(column):
	# initialize your row
	f1.move_to_opt(column, 0)
	dead_pump_list = set()
	for j in range(get_world_size()):
		sun_chance()
		dead_pump_list.add((get_pos_x(), get_pos_y()))
		move(North)
	while len(dead_pump_list) > 0: 
		clone = set()
		for i in dead_pump_list:
			f1.move_to_opt_tuple(i)
			if(get_entity_type() == Entities.Dead_Pumpkin or get_entity_type() == Entities.Sunflower):
				harvest()
				plant(Entities.Pumpkin)
				clone.add(i)
			elif(can_harvest() == False):
				if(get_water() < .90):
					use_item(Items.Water)
				clone.add(i)
		dead_pump_list = clone

def parallel_pump_full():
	# clear the field
	# initialize all the different columns 
	drone_list = []
	for i in range(1, get_world_size()):
		cur_drone = spawn_drone(pumpkin_column, i)
		drone_list.append(cur_drone)
	pumpkin_column(0)
	for i in range(0, get_world_size() -1):
		wait_for(drone_list[i])
	start_time = get_time()
	while(get_time() - start_time < 1):
		measure()
	harvest()
	
if __name__ == '__main__':
	while True:
		parallel_pump_full()
			