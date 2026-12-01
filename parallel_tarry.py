# wanted to try to optimize Tarry's algorithm for parrallelization 

# also wanted to try an A* star variant of this algorithm because I know that A* star is more efficient if you know where you need to go 
# I just don't know how to implement it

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

# a function in order to take in current position and graph and then update itself accordingly
# take in a graph
def cell_decider(graph, previous):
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
	if(current_square[2] == False):
		# do something
		current_square[2] = True
		previous = South
		move(North)
	elif(current_square[3] == False):
		# do something
		current_square[3] = True
		previous = North
		move(South)
	elif(current_square[4] == False):
		# do something
		current_square[4] = True
		previous = West
		move(East)
	elif(current_square[5] == False):
		# do something
		current_square[5] = True
		previous = East
		move(West) 
	# if we have explored in all the different directions and haven't found it then we need to go backwards 
	else:
		move(current_square[1])
	return previous 

#I have to pass in previous 
def cell_decider_thread(graph, previous, next_move = None):
	start = (get_pos_x(), get_pos_y())
	if(next_move != None):
		move(next_move)
	while True:
		if(get_entity_type() == Entities.Treasure):
			# using the same amount of weird substance harvests the treasure and starts the maze again
			use_item(Items.Weird_Substance, substance)
			# need to reinit our graph too
			init_graph(graph)
		# get the current node we are at
		current_square = graph[(get_pos_x(), get_pos_y())]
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
		c_move = False
		# if we haven't explored all the new directions yet go in those directions, only do one
		if(current_square[2] == False):
			# do something
			c_move = True
			current_square[2] = True
			previous = South
			next_move = North
		elif(current_square[3] == False):
			# do something
			c_move = True
			current_square[3] = True
			previous = North
			next_move = South
		elif(current_square[4] == False):
			# do something
			c_move = True
			current_square[4] = True
			previous = West
			next_move = East
		elif(current_square[5] == False):
			# do something
			c_move = True
			current_square[5] = True
			previous = East
			next_move = West
		if(c_move == True and num_drones() < max_drones()):
			spawn_drone(cell_decider_thread, graph, previous, next_move)
			next_move = None
		elif(c_move == True):
			move(next_move)
		# if we have explored in all the different directions and haven't found it then we need to go backwards 
		elif((get_pos_x(), get_pos_y()) != start):
			move(current_square[1])
		else:
			break	
	

if __name__ == '__main__':
	# init field for searching for treasure
	clear()
	plant(Entities.Bush)
	use_item(Items.Weird_Substance, substance)
	# initalize the maze 
	graph = {}
	init_graph(graph)
	previous = None
	
	# go into core loop for treasure search
	while True:
		# if we are at the treasure harvest it and start over
		
		previous = cell_decider_thread(graph, previous)
			

			