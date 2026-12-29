# QUESTION 1

random = { 
    "table":["a piece of furniture", " list of facts"],
    "cat":"a small animal "
}

print(random)


# QUESTION 2

languages = {"python", "java", "C++", "python", "javascript",
             "java", "python", "java", "C++", "C"}


print(len(languages))


# QUESTION 3
# WAP to enter marks of 3 sub form the user and store them in a dict startwith an empty dict and add one by one 
# use sub name as key and  marks as value 

marks = {}

sub_1=str(input('enter sub 1:'))
marks.update({"sub 1":sub_1})

sub_2=str(input('enter sub 2:'))
marks.update({"sub 2":sub_2})

sub_3=str(input('enter sub 3:'))
marks.update({"sub 3":sub_3})

print(marks)


# QUESTION 4
# Figure out a way to store 9 and 9.0 as seperate values in the set 
