# files path 
 # os module import to work with files
import os
path = os.path.join('c:/','users','folder') 

print(path)# output c:/users/folder

# os.join() function help to deal with file location

myfiles = ['file1.txt','file2.pdf','file3.py','file4.xlsx']
for file in myfiles:
	path = os.path.join("c:/users/folder1/",file) # make full(absolute) path of file
	print(path)


