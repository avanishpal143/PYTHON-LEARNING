# First program

print("Hello World")

print("Hello, My name is Avanish Pal")

print(23)

print(23 + 76)



# Variable

name = "Avanish Pal"
age = 23
print("Hello, My name is", name)
print("I am", age, "years old.")



# Type

print(type(name))
print(type(age))



# Datatype

# String
name1 = "Avanish Pal"
print(type(name1))

# integers
age1 = 23
print(type(age1))

# Float
height = 5.9
print(type(height))

# Boolean
company = False
Student = True
print(type(company))
print(type(Student))

# None
a = None
print(type(a))



# Print Sum 

x = 15
y = 17
print(x + y)



# Expression Execution

# String & Numeric values can operate together with *
A = 2
B = 3
Txt = "@"
print(A*Txt*B)

# String & String can operate with + (cancatenation)
A = "2"
B = 3
Txt = "@"
print((A + Txt) * B)

# Numeric values can operate with all arithmetic operators
A = 2
B = 3
C = 4
print(A+B*C)

# Arithmetic expression with integer and float will result in float
A = 10
B = 5.0
C = A * B
print(C)

# result of division operator with two integers will be float
A = 1
B = 2
C = A/B
print(C)

# Integer divison with float and int will give int displayed as float
A = 1.5
B = 3
C = A/B
print(C, A/B)

# Floor - This ia a function to find closest integer in minimum like (ex. 4.99 = 4, 3.23 = 3, -2.3 = -3, -5.9 = -6)
# Floor gives closest integer, which is lesser than or equal to the float value.

# Result of (A//B) is same as floor (A/B)
A = 12
B = 5
C = A//B
print(C)

A = -12
B = 5
C = A//B
print(C)

A = 12 
B = -5
C = A//B
print(C)

# Reminder is negative when denominator is negative
A = -5
B = 2
C = A%B
print(C)

A = 5
B = 2
C = A%B
print(C)

A = 5
B = -2
C = A%B
print(C)



# Input in Python 

# String Input
name2 = input("Enter your name: ")
print("Hello", name2)

# Integer Input
age2 = int(input("Enter your age: "))
print("You are", age2, "years old.")

# Float Input
height2 = float(input("Enter your height: "))
print("You are", height2, "feet tall.") 

# Boolean Input
isStudent = bool(int(input("Enter 1 for True and 0 for False: ")))
print("Are you a student?", isStudent)

# None Input
a = None    
print(a)
print(type(a))
a = input("Enter something: ")
print(a)
print(type(a))  

# Type Conversion
# String to Integer
num1 = "10"
num2 = "20"
sum1 = int(num1) + int(num2)
print("The sum is:", sum1)  
print(type(sum1))

# String to Float
num3 = "10.5"
num4 = "20.3"   
sum2 = float(num3) + float(num4)
print("The sum is:", sum2)  
print(type(sum2))

# Integer to String
num5 = 30   
num6 = 40
sum3 = str(num5) + str(num6)
print("The concatenated string is:", sum3)  
print(type(sum3))

# Integer to Float  
num7 = 50
num8 = 60
sum4 = float(num7) + float(num8)
print("The sum is:", sum4)  
print(type(sum4))   

# Float to Integer
num9 = 70.5
num10 = 80.3
sum5 = int(num9) + int(num10)
print("The sum is:", sum5)  
print(type(sum5))   

# Comments in Python
# This is a single-line comment

"""
This is a multi-line comment
that spans multiple lines
"""     
print("Comments are ignored by the interpreter")

# Escape Sequence in Python
print("Hello\nWorld")  # New line
print("Hello\tWorld")  # Tab space
print("Hello\\World")  # Backslash  
print("He said, \"Hello World\"")  # Double quote
print('It\'s a beautiful day')  # Single quote
print("Hello\rWorld")  # Carriage return
print("Hello\bWorld")  # Backspace
print("Hello\fWorld")  # Form feed
print("Hello\vWorld")  # Vertical tab   
print("Hello\aWorld")  # Bell/Alert
print("Hello\0World")  # Null character 
print("Hello\N{SNOWMAN}World")  # Unicode character (Snowman)
print("Hello\u2602World")  # Unicode character (Umbrella)
print("Hello\U0001F600World")  # Unicode character (Grinning Face)
print("Hello\x48World")  # Hexadecimal value (H)
print("Hello\x57orld")  # Hexadecimal value (W)
print("Hello\x6Frld")  # Hexadecimal value (o)              
print("Hello\x72ld")  # Hexadecimal value (r)
print("Hello\x6Cd")  # Hexadecimal value (l)
print("Hello\x64")  # Hexadecimal value (d)         
print("Hello\x20World")  # Hexadecimal value (Space)
print("Hello\x21World")  # Hexadecimal value (!)
print("Hello\x2CWorld")  # Hexadecimal value (,)
print("Hello\x2EWorld")  # Hexadecimal value (.)    
print("Hello\x3FWorld")  # Hexadecimal value (?)
print("Hello\x40World")  # Hexadecimal value (@)
print("Hello\x23World")  # Hexadecimal value (#)    
print("Hello\x24World")  # Hexadecimal value ($)

# Formatted String in Python
name = "Alice"
age = 30
height = 5.5
print(f"Hello, my name is {name}, I am {age} years old and {height} feet tall.")    
print("Hello, my name is {}, I am {} years old and {} feet tall.".format(name, age, height))
print("Hello, my name is {0}, I am {1} years old and {2} feet tall.".format(name, age, height))
print("Hello, my name is {name}, I am {age} years old and {height} feet tall.".format(name=name, age=age, height=height)) 
print("Hello, my name is %s, I am %d years old and %.1f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.2f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.3f feet tall." % (name, age            
, height))
print("Hello, my name is %s, I am %d years old and %.4f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.5f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.6f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.7f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.8f feet tall." % (name, age, height))
print("Hello, my name is %s, I am %d years old and %.9f feet tall." %   (name, age, height))

# String Methods in Python
text = "hello world"
print(text.upper())  # Convert to uppercase         
print(text.lower())  # Convert to lowercase
print(text.capitalize())  # Capitalize first letter
print(text.title())  # Title case   
print(text.strip())  # Remove leading and trailing whitespace
print(text.replace("world", "Python"))  # Replace substring 
print(text.split())  # Split string into list
print(text.find("world"))  # Find substring index
print(text.count("o"))  # Count occurrences of substring
print(text.startswith("hello"))  # Check if string starts with substring
print(text.endswith("world"))  # Check if string ends with substring

# String Slicing in Python
text = "Hello, World!"
print(text[0])  # First character   
print(text[7])  # Eighth character
print(text[-1])  # Last character
print(text[-7])  # Seventh character from end
print(text[0:5])  # Substring from index 0 to 4 
print(text[7:12])  # Substring from index 7 to 11
print(text[:5])  # Substring from start to index 4
print(text[7:])  # Substring from index 7 to end
print(text[-6:])  # Substring from sixth last to end        
print(text[:-7])  # Substring from start to seventh last
print(text[::2])  # Every second character              
print(text[1::2])  # Every second character starting from index 1
print(text[::-1])  # Reverse the string
print(text[5::-1])  # Reverse substring from index 5 to start



