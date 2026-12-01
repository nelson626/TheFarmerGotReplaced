# parallel optimized planting naive
import f1

# function to entity mapping dict
entity_func = ({Entities.Grass: f1.plant_grass_standard, Entities.Bush: f1.plant_bush_standard, Entities.Carrot: f1.plant_carrot_standard, 
 Entities.Tree: f1.plant_tree_standard, Entities.Pumpkin: f1.plant_pumpkin_standard, Entities.Sunflower : f1.plant_sunflower_standard, 
 Entities.Cactus: f1.plant_cactus_standard})

def naive_random():
	previous = Entities.grass
	while True:
		# set the first plant
		chance = random() * 4 // 1
		direction = South
		if chance == 0:
			direction = North
		elif chance == 1:
			direction = East
		elif chance == 2: 
			direction = West
		if(can_harvest() == False):
			if(get_water() < .90):
				use_item(Items.Water)
			#use_item(Items.Water)
			#use_item(Items.Fertilizer)
			move(direction)
			# changing this to grass for now so we don't have to worry about fertilization as much. 
			# CHANGE BACK TO SUNFLOWER IF NEEDED
			 #previous = Entities.Sunflower
			previous = Entities.Grass
			continue
		else:
			entity_func[previous]()
		p_type = Entities.Grass
		x,y =  get_pos_x() - 1, get_pos_y()
		if(get_companion() == None):
			p_type = Entities.Grass
		else:
			p_type, (x, y) = get_companion()
		previous = p_type
		f1.move_to_opt(x, y)
		
if __name__ == '__main__':
	clear()
	while(num_drones() != max_drones()):
		spawn_drone(naive_random)
	naive_random()
		