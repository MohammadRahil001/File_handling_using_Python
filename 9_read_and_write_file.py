path = '/storage/emulated/0/xyz/File _read_write_organize/dummyFile.txt'

with open(path,"w") as f: # w use to create and write mode of file
	f.write("This is a dummy sentence\n")
	# w mode overwrite the file all contents replace with new contents
with open(path,"r")as f:
	print(f.read())# read file using read()

with open(path,"w") as f:
	#write multiple lines
	# overwrite the file 
	f.writelines(("this is line 1\n","this is line 2\n"))# writelines() write multiple lines
	
with open(path,"r")as f:
	print(f.read())
# a mode use to prevent from overwriting files
with open(path,"a") as f: # a mode 
	f.write("this is line 3\n")# write line in last
	
with open(path,"r")as f:
	print(f.read())	
	
# seek(0) and tell() use to find pointer location

with open(path,"a") as f:
	print("pointer location", f.seek(0))# move pointer on the top
	print("pointer location", f.tell()) # tell() tells pointer location
	f.write("this is line 4\n")	
with open(path,"r")as f:
	print(f.read())	
	
