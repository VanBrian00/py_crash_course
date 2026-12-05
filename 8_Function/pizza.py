def make_pizza(size, *toppings):
	"""print list topping yang dipesan."""
	print(f"Daftar topping untuk pizza yang dipesan dengan ukuran {size} inci: ")
	for topping in toppings:
		print(f"- {topping}")
