#shelve module used when you want to store dict , list , object in harddisk . 
# it bulit a ligthwaigth database (key:value) without help of sql or json.
import shelve
shelf_File = shelve.open('my_data')
animals = ['cat','dogs','rabbit']
shelf_File ['animals'] = animals
shelf_File.close()

shelf_File = shelve.open('my_data')
print(type(shelf_File))
print(shelf_File ['animals'])
shelf_File.close()

# mini project 
# store read write and update user data 

# using 'with' block that close file safely

# store user data
with shelve.open('users') as db:
	db['Rahil'] = { 'name' : 'Rahil' ,'age' : 20,'email' : ' rahil@email.com'} # create a user in user file with key Rahil amd value 
	db['Bhai'] = { 'name': 'Bhai','age' : 100,'email' : 'unknown@.com'} # 2nd user (key)
print("user saved ")

# read data
with shelve.open('users') as db:
	print("Rahil profile : " , db['Rahil'])
	print("Bhai profile : ", db['Bhai'])

# write/update data
with shelve.open('users',writeback= True) as db:
	db['Rahil']['age']= 21
	print("Rahil age update : ",db['Rahil'])

# delete user
with shelve.open('users') as db:
	del db['Rahil'] # delete user Rahil	
	
# loop on all user
with shelve.open('users') as db:
	for username in db:
		print(username,"-->",db[username])



