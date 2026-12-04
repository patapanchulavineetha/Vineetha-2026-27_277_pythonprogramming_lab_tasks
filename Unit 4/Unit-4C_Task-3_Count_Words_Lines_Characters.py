try:
    with open("sample.txt", "r") as file:
        content = file.read()

    lines = content.splitlines()
    words = content.split()
    characters = len(content)

    print("Number of lines:", len(lines))
    print("Number of words:", len(words))
    print("Number of characters:", characters)

except FileNotFoundError:
    print("Error: sample.txt file not found.")
