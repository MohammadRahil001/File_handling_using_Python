# absolute and relative paths

#Absolute path : which always begin root folder C:/user/folder1
 
# absolute path show with 2 dots (../folder1)

import os
# give absolute path
print(os.path.abspath('.'))
print(os.path.abspath('./dummyFolder'))
print(os.path.isabs('.')) # False
print(os.path.isabs('/storage'))#True
print(os.path.isabs('/'))#True


# Relatibe path : which relative to program current directory
print(os.path.relpath('dummyFolder','dummyFolder/folder1/anotherFolder'))
#represent with 1 dot (./folder1)
#/storage/emulated/0/xyz/File _read_write_organize

# File _read_write_organize is relative path

