from functions.get_file_content import get_file_content

get_file_content("calculator", "lorem.txt")
print("\n")
get_file_content("calculator", "main.py")
print("\n")
get_file_content("calculator", "pkg/calculator.py")
print("\n")
get_file_content("calculator", "/bin/cat")
print("\n")
get_file_content("calculator", "pkg/does_not_exist.py")