# di bawah ini untuk ngambil semua fungsi.
# import pizza

# kalau mau ambil satu fungsi doang, di bawah ini contohnya
# from pizza import make_pizza
# jika ada lebih dari 1 fungsi spesifik yang mau di ambil bisa tambahin koma.
# Jadi from pizza import make_pizza, fungsi_a, fungsi_b.

# Pakai as seperti contoh di bawah ini untuk mengubah nama fungsi yang dipanggil
from pizza import make_pizza as mp

# jika ingin import semua fungsi yang ketika dipanggil 
# tanpa harus ada file.fungsi bisa pakai tanda bintang*
# di bawah ini contohnya:
# from pizza import *
# Jangan dipakai di projek tim dan untuk panggil file dengan fungsi banyak!!!

# di bawh ini kalau import semua fungsi dari 1 file
# pizza.make_pizza(16, 'Pepperoni')
# pizza.make_pizza(18, 'Cheese', 'mushrooms')

#di bawah ini kalau fungsi yang di import dari pizza.py fungsi spesifik
# atau saat ambil/ salin semua fungsi dengan tanda *
# langsung tulis nama fungsi aja!
# make_pizza(16, 'Pepperoni')
# make_pizza(18, 'Cheese', 'mushrooms')

# di bawah ini jika fungsinya diubah namanya di file ini
mp(14, 'Pepperoni')
mp(17, 'Cheese', 'mushrooms')