import f1

# global variables 
substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)


# for every location in the maze we want to record a list which will consist of the values as followed in order
# 1) Whether it's been visited, a boolean
# 2) The direction from which it was first visited a direction, init to south
# 3) whether we have gone North (if we can), a boolean 
# 4) whether we have gone South (if we can), a boolean 
# 5) whether we have gone East (if we can), a boolean
# 6) whether we have gone West (if we can), a boolean 
# graph[(i, j)] = [False, None, False, False, False, False]
			

def cell_decider(graph, previous, start):
	while True:
		graph = {}
		found = False
		f1.move_to_opt_tuple(start)
		while(can_move(North) == True and can_move(South) == True and can_move(West) == True and can_move(East) == True):
			measure()
		while measure() != None: 
			tresure_pos = measure()
			if(tresure_pos != None and abs(tresure_pos[0] - get_pos_x()) + abs(tresure_pos[1] - get_pos_y()) == 1):
				f1.move_to_opt_tuple(tresure_pos)
			# if we are at the treasure harvest it and start over
			if(get_entity_type() == Entities.Treasure):
				# harvest wait a few seconds and then make a new maze 
				harvest()
				found = True
				break
				
			# lazy evaluation of graph position 
			pos = (get_pos_x(), get_pos_y())
			if pos not in graph:
				# first visit: build the entry right here
				graph[pos] = [True, previous,
							  not can_move(North) or previous == North,
							  not can_move(South) or previous == South,
							  not can_move(East)  or previous == East,
							  not can_move(West)  or previous == West]
			current_square = graph[pos]
			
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
		if(found == True):
			start_time = get_time()
			while(get_time() - start_time < .05):
				measure()
			plant(Entities.Bush)
			use_item(Items.Weird_Substance, substance)
			
	

if __name__ == '__main__':
	clear()
	graph = {}
	# init values needed for search
	previous = None
	i = 0
	# distribute drones evenly 
	if ( i == 0):
		while(num_drones() < max_drones()):
			random_x = random() * 32 // 1 
			random_y = random() * 32 // 1
			tuple = (random_x, random_y)
			spawn_drone(cell_decider, graph, previous, tuple)
		start_time = get_time()
		while(get_time() - start_time < 3):
			measure()
		plant(Entities.Bush)
		use_item(Items.Weird_Substance, substance)
	cell_decider(graph, previous, (0, 0))
	i = i + 1
		
		
			