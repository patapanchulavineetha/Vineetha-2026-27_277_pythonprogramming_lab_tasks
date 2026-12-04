try:
    with open("sample.txt", "r") as source:
        content = source.read()

    with open("copy.txt", "w") as destination:
        destination.write(content)

    print("File copied successfully.")

except FileNotFoundError:
    print("Error: sample.txt file not found.")
