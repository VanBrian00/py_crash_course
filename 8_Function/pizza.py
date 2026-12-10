def make_pizza(size, *toppings):
	"""print list topping yang dipesan."""
	print(f"Daftar topping untuk pizza yang dipesan dengan ukuran {size} inci: ")
	for topping in toppings:
		print(f"- {topping}")


# Kasih 2 baris sebagai pemisah antar fungsi
def fungsi_contoh(
	# jika parameter dari sebuah fungsi ada banyak, melebihi 79/80 karakter
	# lakukan seperti di fungsi ini. Parameter setelah nama fungsi di baris
	# bawah
	parameter_1, parameter_2,
	parameter_3, parameter_4):
	"""Ini hanyalah fungsi contoh!"""

	print("hello world!")

fungsi_contoh(
	"A", "B",
	"C", "D")
# Di atas contoh pemanggilan fungsi jika valuenya panjang lebih baik di lakukan
# seperti contoh di atas!