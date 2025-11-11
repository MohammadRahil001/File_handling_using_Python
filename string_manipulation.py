# string manipulation 

# wirte strings
str1 = ' string 1 ' # single quote
str2 = "string 2" # dubble quote
str3 = """sting3 
and string4 """ # multiline string
print(str1,str2,str3)


# F string
a = 10
b = 20
print(f"value of a = {a} and b = {b}")

# Raw (r) string
print("Hello \ ") #show warning due to escape char '\'

print(r"Hello \ ") # use raw string

# string slicing
def stringSlice():
	s1 = "Hello World"
	print(s1[0]) # return index 0 value
	print(s1[0:5]) # return index 0-4 value
	print(s1[-1]) # return reverse order index value
	print(s1[-5:-1]) # reverse order slicing
	
	print(s1[:3]) # return 0-2 index value
	print(s1[3:]) # return 3-end of string
	
stringSlice()

 
# in and not operators on string

def stringBools():
	s2 = "This is a dummy string"
	print("is" in s2) # True
	print("hello" in s2) # False
	print("IS" in s2) # False case sensitive
	print(" " in s2 ) # True space " " 
	print("a" not in s2) # False
	print("hello" not in s2)#True
	print(" " not in s2)#False
		
stringBools()



# string case sensitibe methods and handling

def StringCaseMethods():
	s1 = 'upper case'
	s2 = 'LOWER CASE'
	s3 = 'SwAp casE'
	s4 ='title CaSe'
	s5= 'capitalizE casE'
	
	# upper case
	print(s1.upper())
	#lower case
	print(s2.lower())
	#swap case
	print(s3.swapcase())
	#title case
	print(s4.title())
	# capitalize case
	print(s5.capitalize())
	
	# isupper to check uppercase
	print(s1.isupper()) #Fasle
	print(s2.isupper()) #True
	
	# islower to check lowercase
	print(s1.islower()) # True
	print(s2.islower()) # True
	
	# use more case function 
	print(s1.upper().lower().title())
	
	s6 = "Hello123"
	s7 = "GoodNight"
	s8 = "12345"
	s9 = "Exillent!!"
	s10 = " space  "
	
	# isalpha() to check only alphabets
	print(s6.isalpha()) #False
	print(s7.isalpha()) #True
	
	# isdecimal() to check only numbers
	print(s6.isdecimal()) # False
	print(s8.isdecimal()) #True 
	
	# isalnum to check alphabets + numbers
	print(s6.isalnum()) #True
	print(s7.isalnum()) #True
	print(s8.isalnum()) #True
	print(s9.isalnum()) # False
	
	# isspace() to check space charector
	print(s6.isspace()) # False
	print(s10.isspace()) #True
	
	# istitle() to check first word and first letter capital and all small
	print(s6.istitle()) # True
	print(s7.istitle()) # False
StringCaseMethods()

def someMoreMethods():
	# startswith()
	s1 = "This is a dummy string"
	s2 = "string number 12"
	print(s1.startswith("this")) # False
	print(s1.startswith("This")) # True
	print(s2.startswith("12")) # False
	
	# endswith()
	print(s1.endswith("String")) # Fasle
	print(s1.endswith("string")) # True
	print(s2.endswith("12")) # True
	
	
	# join and split
	s3 = "Hello world"
	s4 = "This is a dummy string"
	
	# join()
	s5 = " ".join(s4) # add space after every letter
	print(s5)
	lst = ['this', 'is', 'a', 'dummy', 'string']
	print(', '.join(lst)) # join list item with ,
	print(' '.join(lst)) # join list item with ' '
	print('ABC'.join(lst)) # join items with ABC
	
	# split()
	s6 = "This is a dummy string"
	print(s6.split(' ')) # split string into list items
	print(s6.split('i')) # split where i exits 
	
	s7 = ''' this is string1
	this is string2
	this is string3'''
	
	print(s7.split('\n')) # split where new line
	
someMoreMethods()


# Justify Text
def justifyText():
	# rjust --> right justify
	s1 = "Right"
	print(s1.rjust(20))# 20 space minus text size from right print
	print(s1.rjust(20,'=')) # 20 space minus text size form right with '=' print
	
	# ljust() --> left justify
	s2 = "Left"
	print(s2.ljust(20)) # 20 space minus text size from left side print
	print(s2.ljust(20,'#')) # 20 space minus text size  from left use '#'  print
	
	# center() --> center justify
	s3 = "Heading"
	print(s3.center(27)) # make text in center text size included
	print(s3.center(20,'-')) # use '-' at place of space " "	
	
justifyText()

# short example (Bill receipt)
def bill(itemdict, leftwidth, rightwidth):
	print("\n")
	print('Item list'.center(leftwidth+rightwidth-10,'-'))
	
	for x , y in itemdict.items():
		print(x.ljust(leftwidth,'.')+str(y).rjust(rightwidth,))
item= {'abc':11, 'bca':11, 'cba':11}
bill(item,20,20)

