from functions.write_file import write_file

res_string = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print("Result for writing to 'lorem.txt':")
print(res_string)
print("\n")

res_string = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print("Result for writing to 'pkg/morelorem.txt':")
print(res_string)
print("\n")

res_string = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print("Result for writing to '/tmp/temp.txt':")
print(res_string)
print("\n")