import tabula.io

my_file = "three.pdf"

my_table = tabula.read_pdf(my_file, pages = 2)

print(my_table[0])