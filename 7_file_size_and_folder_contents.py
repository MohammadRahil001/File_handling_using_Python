# finding file size and folder contents
import os 

path = '/storage/emulated/0/xyz/File _read_write_organize'
print(os.path.getsize(path)) # give folder size
path = '/storage/emulated/0/xyz/File _read_write_organize/dummyFile.txt'
print(os.path.getsize(path)) # return file size in bytes

# find contents in a folder

path = '/storage/emulated/0/xyz/File _read_write_organize/dummyFolder'
# os.listdir() help to return content of data
print(os.listdir(path)) # return content of a folder

print(os.listdir('.')) # return all content of working directory



