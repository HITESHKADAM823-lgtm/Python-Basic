# File Extension Finder

filename = input("Enter a filename: ")

if "." in filename and not filename.endswith("."):
    extension = filename.rsplit(".", 1)[1]
    print("File extension:", extension)
else:
    print("No file extension found.")
