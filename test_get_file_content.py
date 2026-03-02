from functions.get_file_content import get_file_content

res_string = get_file_content("calculator", "lorem.txt")
print("Result for 'lorem.txt':")
print(len(res_string))
if len(res_string) > 10000:
    res_string = res_string.splitlines()
    print(res_string[len(res_string)-1])
else:
    print(res_string)
print("\n")

res_string = get_file_content("calculator", "main.py")
print("Result for 'main.py':")
print(len(res_string))
if len(res_string) > 10000:
    res_string = res_string.splitlines()
    print(res_string[len(res_string)-1])
else:
    print(res_string)
print("\n")

res_string = get_file_content("calculator", "pkg/calculator.py")
print("Result for 'pkg/calculator.py':")
print(len(res_string))
if len(res_string) > 10000:
    res_string = res_string.splitlines()
    print(res_string[len(res_string)-1])
else:
    print(res_string)
print("\n")

res_string = get_file_content("calculator", "/bin/cat")
print("Result for '/bin/cat':")
print(len(res_string))
if len(res_string) > 10000:
    res_string = res_string.splitlines()
    print(res_string[len(res_string)-1])
else:
    print(res_string)
print("\n")

res_string = get_file_content("calculator", "pkg/does_not_exist.py")
print("Result for 'pkg/does_not_exist.py':")
print(len(res_string))
if len(res_string) > 10000:
    res_string = res_string.splitlines()
    print(res_string[len(res_string)-1])
else:
    print(res_string)
print("\n")