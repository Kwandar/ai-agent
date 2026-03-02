from functions.run_python_file import run_python_file

res_string = run_python_file("calculator", "main.py")
print("Result for running 'main.py':")
print(res_string)
print("\n")

res_string = run_python_file("calculator", "main.py", ["3 + 5"])
print("Result for running 'main.py' with arguments:")
print(res_string)
print("\n")

res_string = run_python_file("calculator", "tests.py")
print("Result for running 'tests.py':")
print(res_string)
print("\n")

res_string = run_python_file("calculator", "../main.py")
print("Result for running '../main.py':")
print(res_string)
print("\n")

res_string = run_python_file("calculator", "nonexistent.py")
print("Result for running 'nonexistent.py':")
print(res_string)
print("\n")

res_string = run_python_file("calculator", "lorem.txt")
print("Result for running 'lorem.txt':")
print(res_string)
print("\n")