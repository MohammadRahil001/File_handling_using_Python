# open a file with relative path

# open function used to open file...
file = open("dummyFile.txt", "r")  # Modes: 'r', 'w', 'a', 'b', 'x'
# r refer to read mode to open file only for read no write work 

# reading file 

lines = file.readlines() # read file in a list formet
print(lines)
file.seek(0) # move pointer to start of file

line = file.readline() # read only single line 
print("\n",line)
file.seek(0)
content = file.read() # read entier file at once
print(content)


file.close() # closed open file
