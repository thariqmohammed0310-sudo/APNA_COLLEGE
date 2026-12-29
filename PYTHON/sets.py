# SETS
# => collection of unrodered items 
# => each item in a list should be immutable and unique
# => duplicae items are not allowed in set 
# => we can all all types of data in it 
# => sets are mutable but the elements inside is immutale 

collection = {1,2,3,4}
print(type(collection))

collection_1 = {}
print(type(collection_1))
# => this prints as type dict because {} reperesents dict
# => for creating a null set we need to create it like 


collection_2 = set()
print(type(collection_2))


# SET METHODS
# 1. set.add()
set_1 = {1,2,"thariq",(3,2,1)}
set_1.add("basim")
# print("set 1 is ",set_1)

# 1. set.remove()
# => removes a particular element 
set_1.remove(1)
# print("set 1 is ",set_1)


# 1. set.clear()
# => clears the entire set 
# set_1.clear()
# print("set 1 is ",set_1)

# 1. set.pop()
# => removes the last element from the set 
# set_1.pop()
# print("set 1 is ",set_1)



# UNION
# ----------
# => combiens both the sets and remove duplicate and add it in asc order 
set1 = { 1,2,3,4,5}
set2 = { 8,2,7,4,5}
print(set1.union(set2))
print(set1.intersection(set2))

