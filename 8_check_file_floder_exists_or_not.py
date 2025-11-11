# check path validity
import os
path = '/storage/emulated/0/xyz/File _read_write_organize'

print(os.path.exists(path)) # return True if path exists
print(os.path.exists("/storage/emulated/0/Floder")) # Return False path not exists

# check is file or is directory
print(os.path.isdir(path)) # return True if given path is directory
print(os.path.isfile(path)) # return Flase if not a directory

print(os.path.isfile("/storage/emulated/0/xyz/File _read_write_organize/dummyFile.txt")) # return True if give a file

print(os.path.isfile("/storage"))

