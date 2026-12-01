# maze testing script
import f1


clear()
f1.move_to_opt(0, 0)
harvest()
plant(Entities.Bush)
while can_harvest() == False:
	move(North)
	move(South)
substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
use_item(Items.Weird_Substance, substance)

while True: 
	chance = random() * 4 // 1 
	direction = South
	if chance == 0:
		direction = North
	elif chance == 1:
		direction = West
	elif chance == 2: 
		direction = East
	if(can_move(direction)):
		move(direction)
