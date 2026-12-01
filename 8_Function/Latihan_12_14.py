# Latihan 12 bab 8

def isi_sandwich(*kumpulan_isi):
	"""Fungsi untuk menerima dan menampilkan isi sandwich"""
	print("sandwich yang dipesan berisi:")
	for isi in kumpulan_isi:
		print(f"- {isi}")

isi_sandwich('Telur', 'tomat')
isi_sandwich('Daging', 'Mie')
isi_sandwich('Sosis', 'Cabe', 'Tomat', 'Keju')

# Latihan 13 bab 8

def build_profile(first, last, **user_info):
	"""membuat dictionary yang berisi semua yang kita tahu tentang user."""
	user_info['first_name'] = first
	user_info['last_name'] = last

	return user_info

about_me = build_profile('Jovan', 'Febrian', location='Jakarta', age='24', religion='Christ')

print(f"\n{about_me}\n")

# Latihan 14 bab 8

def car_info(merk, tipe, **info):
	"""fungsi untuk menampung info sebuah mobil"""
	info['merk'] = merk
	info['tipe'] = tipe
	return info

my_car = car_info('Honda', 'Civic GT', warna = 'Hitam', bahan_bakar = 'bensin')

print(my_car)