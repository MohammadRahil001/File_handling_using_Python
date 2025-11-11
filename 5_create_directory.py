# create directory
import os
'''
#os.makedirs() use to create both single and nested directories
os.makedirs("dummyFolder")
os.makedirs("dummyFolder/folder1/anotherFolder")
'''
# use os.mkdir() to create directory
path = "/storage/emulated/0/xyz/File _read_write_organize/folder1"

'''
print(os.path.isdir(path))
print(os.getcwd())
os.mkdir(path) # create a empty folder
os.rmdir(path) # remove empty folder only
'''


'''
path = '/storage/emulated/0/xyz/File _read_write_organize/dummyFolder/folder1/anotherFolder/hello.txt'
with open(path,'x') as f:
	f.write("hello bro!")
'''