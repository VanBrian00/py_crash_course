# Mendefinisikan sebuah class bernama dog. Harus pakai kapital!
class Dog:
	"""Class untuk memodelkan seekor anjing secara sederhana"""

	def __init__(self, name, age):
		"""Inisialisasi atribut nama dan usia."""
		self.name = name
		self.age = age


	def sit(self):
		"""Method untuk mensimulasikan kemampuan duduk seekor anjing"""
		print(f"{self.name} is now sitting.")

	def roll_over(self):
		"""Method untuk mensimulasikan kemampuan berguling seekor anjing"""
		print(f"{self.name} rolled over!")

# membuat instance dan memasukkannya ke variabel
my_first_dog = Dog('Tono', 3)
my_second_dog = Dog('Mika', 1)

print(f"Nama anjing pertama ku adalah {my_first_dog.name}.")
print(f"Umurnya {my_first_dog.age} Tahun.\n")

my_first_dog.sit()
my_first_dog.roll_over()

print(f"Nama anjing kedua ku adalah {my_second_dog.name}.")
print(f"Umurnya {my_second_dog.age} Tahun.\n")

my_second_dog.roll_over()