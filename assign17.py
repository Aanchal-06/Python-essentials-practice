filename = input("Enter filename: ")

try:
    with open(filename, "r") as file:
        contents = file.read()
        print("\nFile contents:\n")
        print(contents)
except FileNotFoundError:
    print("Error: File not found.")
