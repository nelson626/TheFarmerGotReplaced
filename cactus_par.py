# cactus bubble sort parallel 
import cactus_seq, f1

def plant_cactus():
	harvest()
	if(get_ground_type() == Grounds.Grassland):
		till()
	plant(Entities.Cactus)
	for i in range(2):
		use_item(Items.Water)

# Can't sort in the horizontal direction here as there are race conditions with the other drones, could in the sequential version
def cactus_column(index):
	f1.move_to_opt(index, 0)
	for j in range(get_world_size()):
		plant_cactus()
		if(j > 0 and measure(South) != None and measure(South) > measure()):
			swap(South)
		if(j != get_world_size() -1):
			move(North)
	#lets make a backward pass to try to optimize -- addition to base init
	for j in range(get_world_size()):
		if(j < get_world_size() and measure(South) > measure()):
			swap(South)
		if(j != 0):
			move(South)
	
	# end of addition 
		

def init_cactus():
	drone_list = []
	for i in range(1, get_world_size()):
		cur_drone = spawn_drone(cactus_column, i)
		drone_list.append(cur_drone)
	cactus_column(0)
	for i in range(0, get_world_size() -1):
		wait_for(drone_list[i])
			
		
def parallel_cactus_sort():
	# clear the field
	# initialize all the different columns 
	column = True
	for h in range(2):
		drone_list = []
		for i in range(1, get_world_size()):
			if(column == True): 
				cur_drone = spawn_drone(cactus_seq.cocktail_sort, i)
			elif(column == False): 
				cur_drone = spawn_drone(cactus_seq.cocktail_sort, i, True)
			drone_list.append(cur_drone)
		if(column == True):
			cactus_seq.cocktail_sort(0)
		elif(column == False):
			cactus_seq.cocktail_sort(0, True)
		for i in range(0, get_world_size() -1):
			wait_for(drone_list[i])
		column = False
	harvest()
	
if __name__ == '__main__':
	clear()
	while True:
		init_cactus()
		parallel_cactus_sort()