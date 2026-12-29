# LOOPS
# => used to repeat instructions 
# while loop and for loop 

# count = 1
# while count <= 5 : 
#     print('hello')

#     count += 1

# print(count)


# PRINT ONE TO FIVE
# i = 1
# while i<=5:
#     print(i)
#     i += 1

# print('loop ended ') 

# OUTPUT
# 1
# 2
# 3
# 4
# 5
# loop ended 

# j = 5
# while j >= 1:
#     print(j)
#     j -= 1

# print(' reverse printing loop ended ') 



# # QUESTION 1 : PRINT NUMBERS 1 TO 100 
# num = 1 
# while num<=100:
#     print(num , num)
#     num += 1


# # QUESTION 2 : PRINT NUMBERS 100 TO 1 
# num = 100 
# while num >= 1:
#     print(num )
#     num -= 1


# # QUESTION 3 : PRINT MULTIPLICATION TABLE OF NUMBER N  
# num=3
# i=1
# while i<=10:
#     print(num * i)

#     i+=1


# # QUESTION 4 : SEARCH FOR A NUMBER  IN THIS LIST USING LOOP :
# this is called TRAVERSE - travelling through each of the element in the array 
# list = [1,4,9,16,25,36,49,64,81,100]

# idx = 0
# while idx < len(list) :
#     print(list[idx])
#     idx += 1 


# heroes = ["ironman" , "superman" , "spiderman" , "batman"]
# idx = 0
# while(idx < len(heroes)):
#     print(heroes[idx])
#     idx += 1


# # QUESTION 5 : SEARCH FOR A NUMBER X  IN THIS TUPPLE USING LOOP :
# tup_array = (1,4,9,16,25,36,49,64,81,100)
# # x = 49 
# x = int(input("enter the element that you want to find : "))
# for idx in range(len(tup_array)):
#     if tup_array[idx] == x:
#         print('FOUND ELEMENT AT INDEX', idx)
#         break
# else:
#     print('NOT IN THIS TUPPLE')


# CONTINUE
# --------------
# i=1
# while i<=5:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)   
#     i += 1


# BREAK
# i=1

# while i <= 5:
#     print(i)
#     if(i == 3):
#         break
#     i += 1



# PRINT EVEN NUMBERS 
i = 3
while  i<=10:
    if(i % 2 == 0):
        i += 1 
        print(i)
        continue
    i +=1 



