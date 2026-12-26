from functions.get_file_content import get_file_content, MAX_CHARS

file_content = get_file_content("calculator","lorem.txt")
print(f"lorem.txt length: {len(file_content)}")
if len(file_content) > MAX_CHARS:
    print("lorem.txt truncated: True")

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))