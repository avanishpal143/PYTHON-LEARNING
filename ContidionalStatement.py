# Conditional Statement 

# light = input("Light Color : ")
# if(light == "red"):
#     print("Stop")
# elif(light == "yellow"):
#     print("Look")
# elif(light == "green"):
#     print("Go")
# else:
#     print("Light is Broken")




marks = int(input("Marks : "))
if(marks >= 90):
    print("A")
elif(marks >= 80 and marks < 90):
    print("B")
elif(marks >= 70 and marks < 80):
    print("C")
elif(marks >= 60 and marks < 70):
    print("D")
else:
    print("E")