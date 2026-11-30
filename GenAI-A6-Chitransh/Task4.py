try:
    filename = input("Enter filename: ")
    with open(filename, "r") as file:
        for i in range(3):
            line = file.readline()
            if line == "":
                break
            print(line, end="")
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission denied")
finally:
    print("\nFile operation attempted.")