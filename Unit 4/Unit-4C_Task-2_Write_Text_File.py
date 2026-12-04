file = open("output.txt", "w")

text = input("Enter a line of text: ")
file.write(text)

file.close()

print("Text successfully written to output.txt")
