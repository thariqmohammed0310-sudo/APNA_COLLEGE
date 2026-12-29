# HOW TO CHECK WHETHER A LIST IS A PALINDROME OR NOT
list1 = [1,2,3]
list2 = [1,2,1]
copy_list1 = list1.copy()
copy_list2= list2.copy()
copy_list1.reverse()
copy_list2.reverse()

if copy_list2 == list2:
    print('is palindrome')
else:
    print('not palindrome')

# print(copy_list1)
 

#  TUPLE 
# WAP TO COUNT THE NUMBER OF STUDENTS WITH GRADE 'A' IN THE FOLLOWING TUPLE.
tup = ('C','D','A','A','B','B','A')
print(tup.count('A'))


# STORE THE ABOVE VALUES IN THE LIST AND SORT THEM FROM "A" TO "D"
list_values = ['C','D','A','A','B','B','A']
print(list_values.sort())
print(list_values)
 
 