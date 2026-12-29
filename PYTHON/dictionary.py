school ={
    "name":"chinmaya",
    "place":"thripunithra",
    "count":[1,2,3,4,5]
}

print(school.keys())
# print(school)



#nested dictionary
student ={
    "name":"thariq",
    "place":"thripunithra",
    "marks":{
        "phy":12,
        "chem":35,
        "math":70,
    }
}

print(student)
# {'name': 'thariq', 'place': 'thripunithra', 'marks': {'phy': 12, 'chem': 35, 'math': 70}}
print(student["marks"])
# {'phy': 12, 'chem': 35, 'math': 70}
print(student["marks"]["chem"])
# 35
print(student.keys())
# dict_keys(['name', 'place', 'marks'])



# TYPECASTNG TO THE FORAMT THAT WE WANT 
# ------------------------------------------

# -> we hv typecasted the dictionary to list format 
print(list(student.keys()))
# ['name', 'place', 'marks']

# -> to get the length of the dict
print(len(student))
# 3



# METHODS
# ---------

# 1. .items
# -> returns all the values
print(student.items())
# dict_items([('name', 'thariq'), ('place', 'thripunithra'), ('marks', {'phy': 12, 'chem': 35, 'math': 70})])
print(list(student.items()))
# [('name', 'thariq'), ('place', 'thripunithra'), ('marks', {'phy': 12, 'chem': 35, 'math': 70})]



#  2) .get
# ---------------
# print(student["marks1"])
# ->  whenever we are printing something that is not there in the dictionary this method show error
# -> rest of the lines wont print , the code execution stops here when showing error 
print(student.get("marks1"))
# -> this prints none , bcoz this is the right method

#  2) .update
# ---------------
student.update({"city":"delhi","age":34})
print(student)