clear()
while True:
#want to move around the field
	if can_harvest():
		harvest()
		plant(Entities.bush)
	move(South)
	move(East)