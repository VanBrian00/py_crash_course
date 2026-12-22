def build_person(first_name, last_name):
	"""Return a dictionary of information about a person."""
	person = {'first': first_name, 'last': last_name}
	
	return person

musician = build_person('john', 'steward')
print(musician)

# Pembuatan fungsi dengan nama sama ke dua kali akan menimpa yang pertama.
def build_person(first_name, last_name, age=None):
	"""Return a dictionary of information about a person."""
	person = {'first': first_name, 'last': last_name}

	# Jika user memberikan argumen age maka
	if age:
		# Dictionary person nambahin 'age' = nilai di argumen
		person['age'] = age

	# memberikan pemanggil fungsi dictionary person.
	return person

musician = build_person('Fufu', 'Fafa', 52)
print(musician)

# Untuk di pakai di latihan ke 16 bab 8
def fungsi_test(first_name, last_name, age=None):
	"""Return a dictionary of information about a person."""
	person = {'first': first_name, 'last': last_name}

	# Jika user memberikan argumen age maka
	if age:
		# Dictionary person nambahin 'age' = nilai di argumen
		person['age'] = age

	# memberikan pemanggil fungsi dictionary person.
	return person