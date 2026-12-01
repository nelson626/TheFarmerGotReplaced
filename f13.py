# ** need to evaluate why this function is so much worse than f12

# polyculture optimized planting naive
import f1

# function to entity mapping dict
entity_func = ({Entities.Grass: f1.plant_grass_standard, Entities.Bush: f1.plant_bush_standard, Entities.Carrot: f1.plant_carrot_standard, 
 Entities.Tree: f1.plant_tree_standard, Entities.Pumpkin: f1.plant_pumpkin_standard, Entities.Sunflower: f1.plant_sunflower_standard, 
 Entities.Cactus: f1.plant_cactus_standard})

if __name__ == '__main__':
	previous = Entities.grass
	while True:
		# evaluate directional chance
		chance = random() * 4 // 1 
		direction = South
		x, y = get_pos_x(), get_pos_y()
		if chance == 0:
			y = y + 1
		elif chance == 1:
			x = x + 1
		elif chance == 2: 
			x = x - 1
		else:
			y = y - 1
		# if we can't harvest accelerate growth and plant a sunflower on the next iteration
		if(get_companion() != None and can_harvest() == False):
			use_item(Items.Water)
			use_item(Items.Water)
			use_item(Items.Fertilizer)	
			previous, (x, y) = get_companion()
		else:
			previous = Entities.Carrot
		f1.move_to_opt(x, y)
		entity_func[previous]()
		
		
			
		
		