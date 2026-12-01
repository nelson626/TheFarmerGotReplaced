import f1
# big pumpkin 
		
def pumpkin_init():
	clear()
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			harvest()
			till()
			plant(Entities.Pumpkin)
			move(North)
		move(East)

def pumpkin_init_sun():
	clear()
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			sun_chance()
			if(i > 0 and (measure(West) == None or measure(West) < 20)):
				move(West)
				harvest()
				plant(Entities.Pumpkin)
				move(East)
			move(North)
		move(East)
		

def pumpkin_replant():
	f1.move_to(0, 0)
	dead_pump_list = []
	for i in range(get_world_size()):
		lateral = East
		vertical = North
		if(i % 2 == 1):
			vertical = South
		for j in range(get_world_size()):
			if(get_entity_type() == Entities.Dead_Pumpkin):
				harvest()
				plant(Entities.Pumpkin)
				dead_pump_list.append( (get_pos_x(), get_pos_y()))
			if j != get_world_size():
				move(vertical)
		move(lateral)
	# now that we have the list of dead pumpkins iterate over that
	while(len(dead_pump_list) > 0):
		dead_pump_list_clone = []
		for i in range(len(dead_pump_list)):
			f1.move_to(dead_pump_list[i][0], dead_pump_list[i][1])
			if(get_entity_type() == Entities.Dead_Pumpkin):
				harvest()
				plant(Entities.Pumpkin)
				dead_pump_list_clone.append( (get_pos_x(), get_pos_y()))
			elif( can_harvest() == False):
				dead_pump_list_clone.append( (get_pos_x(), get_pos_y()))
		dead_pump_list = dead_pump_list_clone
		
def sun_chance():
	harvest()
	if(get_ground_type() != Grounds.Soil):
		till()
	chance = random() * 3 // 1
	if(chance == 1 and get_pos_x() < get_world_size() -1):
		plant(Entities.Sunflower)
		use_item(Items.Fertilizer)
		use_item(Items.Water)
	else:
		plant(Entities.Pumpkin)
		


if __name__ == '__main__':
	while True:
		# start of pumpkin script		
		pumpkin_init_sun()
		pumpkin_replant()
		harvest()
		
	