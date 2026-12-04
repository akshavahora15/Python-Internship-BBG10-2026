
with open("Input.txt", "w") as f:
    f.write("Hello, this is my Input file.\n")
    f.write("I am learning Python File Handling.\n")
    f.write("This content will be copied to copy.txt\n")

print("Input.txt created!")

with open("Input.txt", "r") as source:
    content = source.read()

with open("copy.txt", "w") as destination:
    destination.write(content)

print("File copied successfully!")

with open("copy.txt", "r") as f:
    print("\n--- copy.txt content ---")
    print(f.read())