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