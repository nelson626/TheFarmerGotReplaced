import f1

# takes in a tuple in the first argument which is where we want to initialize the drone	
def mine_down(tuple):
	f1.move_to_opt_tuple(tuple)
	while True:
		dig()	

def get_starting_points():
	list = []
	# going to 
	for i in range(4):
		for j in range(8):
			list.append((i * 8, j * 4)) 	
	return list

def mine_down_fast():
	f1.move_to_opt_tuple((get_world_size() /2, get_world_size()/2))
	while True:
		dig()

if __name__ == '__main__':
	clear()
	# get starting points for all the drones
	starting_points = get_starting_points()
	# initialize the swarm
	for i in range(1, get_world_size()):
		cur_drone = spawn_drone(mine_down_fast)
		#cur_drone = spawn_drone(mine_down, starting_points[i])
	#mine_down(starting_points[0])
	mine_down_fast()
		

	