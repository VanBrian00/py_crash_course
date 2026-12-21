# Untuk Soal 8-15
import printing_functions

# Untuk Soal 8-16
import person
from person import build_person
from person import build_person as bp
import person as p
from person import *


# Jawaban Soal 8-15

uprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

# Process print desains
printing_functions.print_models(uprinted_designs, completed_models)
# tampilkan apakah masih ada yang belum di print
printing_functions.show_completed_models(uprinted_designs)
# tampilkan yang sudah di print
printing_functions.show_completed_models(completed_models)

# Jawaban Soal 8-16

orang = person.build_person("Jovan", "Febrian", 24)
print(f"\n{orang}")
orang_2 = build_person("Dede", "Cipto")
print(f"\n{orang_2}")
orang_2 = build_person("Dede", "Cipto", 30)
print(f"\n{orang_2}")
orang_3 = bp("Abun", "Chin")
print(f"\n{orang_3}")
orang_4 = p.build_person("Bam", "Cen")
print(f"\n{orang_4}")
orang_5 = fungsi_test("Kunyit", "Asem")