from functions.get_file_content import get_file_content

text1 = get_file_content("calculator", "lorem.txt")
print(len(text1))
print(text1[-100:])

text2 = get_file_content("calculator", "main.py")
print(text2)
text3 = get_file_content("calculator", "pkg/calculator.py")
print(text3)
text4 = get_file_content("calculator", "/bin/cat")
print(text4)
text5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(text5)
