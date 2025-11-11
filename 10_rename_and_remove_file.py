import os 
# rename and remove files
path = "/storage/emulated/0/xyz/File_read_write_organize"
print(os.path.exists(path))
print(os.getcwd())

# os.rename("oldfile","newfile")

#os.rename("dummyFile.txt","newfile.txt")#rename a existing file

#os.rename("dummyFolder","newFoldet")#rename a folder

# remove a file or folder
#os.mkdir("tem") # create directory
#os.rmdir("temp") # remove directory
'''
with open("newfile.txt","w") as f:
	f.write("hello")
os.remove("newfile.txt")
'''
