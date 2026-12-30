# # function definition 
# def calc(a,b): # parameters 
#     sum = a+b
#     print(sum)
#     return sum 

# calc(4,5) # function call ; 4,5 - arguments 


# # FINDING THE AVERAGE 
# def avg(a,b,c):
#     sum = a+b+c
#     avg = sum/3
#     print(avg)
#     return avg

# avg(1,2,3)


# # WAF TO PRINT THE LENGTH OF A LIST ( LIST IS THE PARAMETER)
# cities = ["delhi","mumbai","kerala"]

# print(cities[0] , end=' ')
# print(cities[1])

# def len_cities(list):
#     print(len(list))

# len_cities(cities)



# # WAF TO PRINT THE ITEMS OF A LIST ( LIST IS THE PARAMETER)
# cities = ["delhi","mumbai","kerala"]
# def city_list(list):
#     for item in cities:
#         print(item , end=' ')

# city_list(cities)


# # WAF TO FIND THE FACTORIAL OF N( N IS THE PARAMETER)
# def calc_fact(n):
#     factorial = 1
#     for i in range(1,n+1):
#         factorial = factorial * i
#     print(factorial) 

# calc_fact(10)
 

# # WAF TO CONVERT USD TO INR 
# def inr_converter(n):
#     inr_val = n * 83
#     print(n ,"USD = ", inr_val , "INR" )

# inr_converter(10)


import os
import requests

API_KEY = os.environ["EXCHANGE_API_KEY"]

def aed_to_inr(amount):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/AED"
    data = requests.get(url).json()
    rate = data["conversion_rates"]["INR"]
    inr_val = amount * rate
    print(amount, "AED =", round(inr_val, 2), "INR")

aed_to_inr(10)