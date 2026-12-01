import f1

# global variables 
substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)

# a function for reinitializing the graph we will use to traverse the maze in a depth first fashion 
def init_graph(graph): 
	# initilize dictionary mapping of points in the maze(nodes in our graph) to structs that represent the nodes(lists in this instance because we can't define structs)
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			# for every location in the maze we want to record a list which will consist of the values as followed in order
			# 1) Whether it's been visited, a boolean
			# 2) The direction from which it was first visited a direction, init to south
			# 3) whether we have gone North (if we can), a boolean 
			# 4) whether we have gone South (if we can), a boolean 
			# 5) whether we have gone East (if we can), a boolean
			# 6) whether we have gone West (if we can), a boolean 
			graph[(i, j)] = [False, None, False, False, False, False]
			

def cell_decider(graph, previous, start):
	f1.move_to_opt_tuple(start)
	while(can_move(North) == True and can_move(South) == True and can_move(West) == True and can_move(East) == True):
		measure()
	while measure() != None: 
		tresure_pos = measure()
		if(tresure_pos != None and abs(tresure_pos[0] - get_pos_x()) + abs(tresure_pos[1] - get_pos_y()) == 1):
			f1.move_to_opt_tuple(tresure_pos)
		# if we are at the treasure harvest it and start over
		if(get_entity_type() == Entities.Treasure):
			# using the same amount of weird substance harvests the treasure and starts the maze again
			harvest()
			break
		
		
		# get the current node we are at
		current_square = graph[(get_pos_x(), get_pos_y())]
		# prematurely prune directions we can't move in
		if(current_square[0] == False):
			current_square[1] = previous 
			if(can_move(North) == False or current_square[1] == North):
				current_square[2] = True
			if(can_move(South) == False or current_square[1] == South):
				current_square[3] = True
			if(can_move(East) == False or current_square[1] == East):
				current_square[4] = True
			if(can_move(West) == False or current_square[1] == West):
				current_square[5] = True
			# set the flag telling us if we have seen this space to true
			current_square[0] = True
		
		# if we haven't explored all the new directions yet go in those directions, only do one
		c = (random() * 4 // 1) + 2
		checker = False
		for i in range(4):
			if(current_square[c] == False):
				checker = True
				current_square[c] = True
				if(c == 2):
					previous = South
					move(North)
				elif(c == 3):
					previous = North
					move(South)
				elif(c == 4):
					previous = West
					move(East)
				elif(c == 5):
					previous = East
					move(West) 
				break
			if(c == 5):
				c = 2
			else:
				c = c + 1
		# if we have explored in all the different directions and haven't found it then we need to go backwards 
		if(checker == False):
			move(current_square[1])
	

if __name__ == '__main__':
	graph = {}
	# init values needed for search
	previous = None
	
	# go into core loop for treasure search
	while True:
		clear()
		init_graph(graph)
		# distribute drones evenly 
		while(num_drones() < max_drones()):
			random_x = random() * 32 // 1 
			random_y = random() * 32 // 1
			tuple = (random_x, random_y)
			spawn_drone(cell_decider, graph, previous, tuple)
		start_time = get_time()
		while(get_time() - start_time < 2):
			measure()
		plant(Entities.Bush)
		use_item(Items.Weird_Substance, substance)
		cell_decider(graph, previous, (0, 0))
		
		
			
		
		
			