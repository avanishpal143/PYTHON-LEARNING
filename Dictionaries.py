#  They are stored in key value pairs

dict = {
    "name" : "Avanish",
    "subjects" : ["Math", "Java", "C", "Python"],
    "Topics" : ("Set", "dict"),
    "age" : 18,
    "is_adult" : True,
    "marks" : 94.6,
    True : "Yes"
}

dict["name"] = "Avi"
dict["surname"] = "Pal"
print(dict)
print(dict["age"])
print(dict["marks"])
print(dict["subjects"])
print(type(dict))

print(dict.keys())
print(dict.values())
print(dict.items())
print(dict.get("name"))
print(dict.update({"city" : "gorakhpur"}))
print(dict)