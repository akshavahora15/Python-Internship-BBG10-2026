with open("my_story.txt", "a") as file:
    file.write("Date: 2026-07-22\n")

print("Line appended!")

with open("my_story.txt", "r") as file:
    print(file.read())