# # RANGE FUNCTION 
# # 1. QUESTION 1 - PRINT A ELEMENT OF THE FOLLOWING LIST USING A LOOP
# list = [1,4,9,16,25,36,49,64,81,100]

# for i in list:
#     print(i)

# # 2. QUESTION 2 - SEARCH FOR A NUMBER X IN THIS TUPLE USING LOOP:
# list_tup = (1,4,9,16,25,36,49,64,81,100)
# x = 49
# for idx, i in enumerate(list_tup):
#     if i == x:
#         print("element found at index", idx)
#         break

# else:
#     print("element not found")



# # 3. QUESTION 3 - PRINT NUMBERS FROM 1 TO 100 
# for i in range(1,101):
#     print(i)


# # 4. QUESTION 4 - PRINT NUMBERS FROM 100 TO 1
# for i in range(100,0,-1):
#     print(i)


# # 5. QUESTION 5 - PRINT THE MULTIPLICATION TABLE OF NUMBER N 
# num = int(input('enter the number : '))
# for i in range(1 , 11 ):
#     print( num * i)


# # 6. QUESTION 6 - WRITE A PROGRAM TO FIND SUM OF FIRST N NUMBERS (USING WHILE)
# n = int(input('enter the number : '))
# i = 1
# sum = 0
# while i <= n:
#     sum += i
#     i += 1
# print("total sum is : ",sum)


# # # 7. QUESTION 7 - WRITE A PROGRAM TO FIND SUM OF FIRST N NUMBERS (USING FOR)
# n = int(input('enter the number : '))
# i = 0
# sum = 0
# for i in range(1 ,n+1):
#     sum += i 

# print("total sum is :",sum)


# 8. WRITE A PROGRAM TO FIND A FACTORIAL OF FIRST N NATURAL NUMBERS ( USING FOR LOOP )
n = int(input('enter the number : '))
factorial = 1
for i in range(1 , n+1):
    factorial *= i
print("factorial of ", n , "is" , factorial)
