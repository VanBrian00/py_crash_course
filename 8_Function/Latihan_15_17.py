import printing_functions

# Soal 8-15

uprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

# Process print desains
printing_functions.print_models(uprinted_designs, completed_models)
# tampilkan apakah masih ada yang belum di print
printing_functions.show_completed_models(uprinted_designs)
# tampilkan yang sudah di print
printing_functions.show_completed_models(completed_models)