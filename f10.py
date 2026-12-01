import f1
# cactus function 

# initialize the cactus field

# sun version of cactus init 
def cactus_init_sun():
	clear()
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			sun_chance()
			if (i > 0 and measure(West) > 9 ):
				move(West)
				harvest()
				plant(Entities.Cactus)
				move(East)
			move(North)
		move(East)
		
# sun version of bubble sort 



# initialize the cactus field
def cactus_init():
	clear()
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			harvest()
			till()
			plant(Entities.Cactus)
			if(i > 0 and measure() < measure(West)):
				swap(West)
			if(j > 0 and measure() < measure(South)):
				swap(South)
			move(North)
		move(East)
	
def cactus_init_row(row_index):
	f1.move_to(0, row_index)
	for i in range(get_world_size()):
		harvest()
		till()
		plant(Entities.Cactus)
		move(East)
		
def cactus_init_col(col_index):
	f1.move_to(col_index, 0)
	for i in range(get_world_size()):
		harvest()
		till()
		plant(Entities.Cactus)
		move(North)

# need to sort a row or column 
def bubble_sort(index, isCol = False):
	# defining default as row
	Forward = East
	Backward = West
	# if its a column instead forward is north
	if isCol:
		Forward = North
		Backward = South
	isSorted = False
	end_index = get_world_size() -1
	while isSorted == False:
		# go to start position
		if isCol:
			# column indexing
			#f1.move_to(index, 0) - substituting in the optimal move to 
			f1.move_to_opt(index, 0)
		else:
			# row indexing
			#f1.move_to(0, index) - substituting in the optimal move to
			f1.move_to_opt(0, index)
		# set isSorted to True 
		isSorted = True
		for i in range(end_index):
			if measure(Forward) < measure():
				# if we see that 
				swap(Forward)
				isSorted = False
				end_index = i
			move(Forward)
		for i in range(end_index):
			if measure(Backward) > measure():
				# if we see that 
				swap(Backward)
				isSorted = False
			move(Backward)	

# need to sort a row or column 
def bubble_sort_opt(index, isCol = False):
	# defining default as row
	Forward = East
	Backward = West
	# if its a column instead forward is north
	if isCol:
		Forward = North
		Backward = South
	isSorted = False
	end_index = get_world_size() -1
	begin_index = 0
	while isSorted == False:
		# go to start position
		if isCol:
			# column indexing
			f1.move_to(index, begin_index)
		else:
			# row indexing
			f1.move_to(begin_index, index)
		# set isSorted to True 
		isSorted = True
		for i in range(begin_index, end_index):
			if measure(Forward) < measure():
				# if we see that 
				swap(Forward)
				isSorted = False
				end_index = i
			move(Forward)
		# need to set index on the way back as well
		if(isCol):
			i = get_pos_y()
		else:
			i = get_pos_x()
		# use the preivous beginning index if we make no swaps
		temp = begin_index
		while i > begin_index:
			if measure(Backward) > measure():
				# if we see that 
				swap(Backward)
				isSorted = False
				temp = i
			move(Backward)
			i = i - 1
		begin_index = temp	
		

# need to sort a row or column 
def bubble_sort_parallel(index, isCol = False):
	if(isCol):
		f1.move_to_opt(index, 0)
	else:	
		f1.move_to_opt(0, index)
	# defining default as row
	Forward = East
	Backward = West
	# if its a column instead forward is north
	if isCol:
		Forward = North
		Backward = South
	isSorted = False
	end_index = get_world_size() -1
	begin_index = 0
	while isSorted == False:
		# go to start position
		if isCol:
			# column indexing
			f1.move_to(index, begin_index)
		else:
			# row indexing
			f1.move_to(begin_index, index)
		# set isSorted to True 
		isSorted = True
		for i in range(begin_index, end_index):
			if measure(Forward) < measure():
				# if we see that 
				swap(Forward)
				isSorted = False
				end_index = i
			move(Forward)
		# need to set index on the way back as well
		if(isCol):
			i = get_pos_y()
		else:
			i = get_pos_x()
		# use the preivous beginning index if we make no swaps
		temp = begin_index
		while i > begin_index:
			if measure(Backward) > measure():
				# if we see that 
				swap(Backward)
				isSorted = False
				temp = i
			move(Backward)
			i = i - 1
		begin_index = temp	
		
def bubble_sort_row(row_index):
	isSorted = False
	end_index = get_world_size() -1
	while isSorted == False:
		# go to start position
		f1.move_to(0, row_index)
		# set isSorted to True 
		isSorted = True
		for i in range(end_index):
			if measure(East) < measure():
				# if we see that 
				swap(East)
				isSorted = False
				end_index = i
			move(East)
		move(East)
		for i in range(end_index):
			if measure(West) > measure():
				# if we see that 
				swap(West)
				isSorted = False
			move(West)	
			
def bubble_sort_column(col_index):
	isSorted = False
	end_index = get_world_size() -1
	while isSorted == False:
		# go to start position
		f1.move_to(col_index, 0)
		# set isSorted to True 
		isSorted = True
		#forward pass
		for i in range(end_index):
			if measure(North) < measure():
				# if we see that 
				swap(North)
				isSorted = False
				end_index = i
			move(North)
		move(North)
		#backward pass
		for i in range(end_index):
			if measure(South) > measure():
				# if we see that 
				swap(South)
				isSorted = False
			move(South)	
				
def sun_chance():
	harvest()
	if(get_ground_type() != Grounds.Soil):
		till()
	chance = random() * 3 // 1
	if((chance == 1 or chance == 2) and get_pos_x() < get_world_size() -1):
		plant(Entities.Sunflower)
		while measure() < 10:
			harvest()
			plant(Entities.Sunflower)
		use_item(Items.Fertilizer)
		use_item(Items.Water)
	else:
		plant(Entities.Cactus)
		
		
if __name__ == '__main__':
	# our main method
	while True:
		cactus_init_sun()
		for i in range(get_world_size()):
			bubble_sort_opt(i)
		for i in range(get_world_size()):
			bubble_sort_opt(i, True)
		f1.move_to(0, 0)
		harvest()
					
	# testing block rows 
	#clear()
	#cactus_init_row(0)
	#bubble_sort_row(0)
				
	# testing block columns
	#clear()
	#cactus_init_col(0)
	#bubble_sort_column(0)
		
	# testing general bubble sort
	clear()
	cactus_init_row(0)
	bubble_sort_opt(0)