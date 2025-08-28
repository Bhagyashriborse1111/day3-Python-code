file_name = "example.txt"

with open(file_name, "a") as file:
    text = input("Enter the text to append: ")
    file.write(text + "\n")

    print(f"Text appended to {file_name} successfully!")