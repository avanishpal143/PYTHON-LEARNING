#  Basic how we can write string

str1 = "Avanish Pal"
str2 = 'Avi'
str3 = """ This is a Toy"""


# Nest Line in a sentence

str5 = "Hello My name is Avanish Pal.\nAnd I Study in PST."
print(str5)


#  For Tab Space
str6 = "Hello My name is Avanish Pal.\tAnd I Study in PST."
print(str6)


#  Concatenation 
st = "Ava"
th = "nish"
print(st + th)

# Lenth of String

print(len(st))


# Indexing

name = "Avanish"
print(name[2])

#  Slicing

sth = "ApnaCollage" 
print(sth[1 : 3]) 
print(sth[-5: -1]) 

sen = "I am a coder"
print(sen.endswith("er"))
print(sen.capitalize())
print(sen.replace("am", "was"))
print(sen.find("a"))
print(sen.find("o"))
print(sen.count("am"))