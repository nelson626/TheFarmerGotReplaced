while True:
#want to move around the field
	if can_harvest():
		harvest()
		till()
		plant(Entities.Carrot)
	move(South)