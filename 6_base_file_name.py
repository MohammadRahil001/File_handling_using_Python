# base file name and directory name 
import os
# storage/emulate/0/xyz/File_read_write_organize --> directory name 

#6_base_file_name.py --> base name
path = '/storage/emulate/0/xyz/File_read_write_organize/6_base_file_name.py'
print(os.path.basename(path)) # return base name


print(os.path.dirname(path)) # return directory name

print(os.path.split(path)) # give both directory and base file name

# split all directories in list format
# os.path.sep use to seperate the folders
print(path.split(os.path.sep))

print("storage/emulate/0".split(os.path.sep))
