with open("my_story.txt", "r") as file:
    content = file.read()
    words = content.split()
    print(f"Total words: {len(words)}")