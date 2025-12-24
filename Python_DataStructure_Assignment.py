# 1. Create a list by picking an odd - index items from the first list and even - index items from the second
'''
Given - l1 = [3,6,9,12,15,18,21] l2 = [4,8,12,16,20,24,28]
output - [6,12,18,4,12,20,28]
'''

# Solution
l1 = [3, 6, 9, 12, 15, 18, 21]
l2 = [4, 8, 12, 16, 20, 24, 28]

result = []

# odd index items from l1
for i in range(1, len(l1), 2):
    result.append(l1[i])

# even index items from l2
for i in range(0, len(l2), 2):
    result.append(l2[i])

print(result)

# Short / advanced way -
result = l1[1::2] + l2[0::2]
print(result)

# 2. Remove and add item in a list
'''
WAP to remove the item present at index 4 and add it to the 2nd position and at the end of the list
Given - list1 = [54,44,27,79,91,41]
'''

# Solution
list1 = [54, 44, 27, 79, 91, 41]

# remove item at index 4
item = list1.pop(4)

# add item at 2nd position (index 1)
list1.insert(1, item)

# add item at the end
list1.append(item)
print(list1)

# 3. Slice list into 3 equal chunks and reverse each chunk
'''
Given - sample_list = [11,45,8,23,14,12,78,45,89]

output - 
chunk 1 [11,45,8]
after reversing it [8,45,11]
chunk 2 [23,14,12]
after reversing it [12,14,23]
chunk 3 [78,45,89]
after reversing it [89,45,78]
'''

# Solution
sample_list = [11, 45, 8, 23, 14, 12, 78, 45, 89]

chunk_size = len(sample_list) // 3

for i in range(0, len(sample_list), chunk_size):
    chunk = sample_list[i:i + chunk_size]
    print(chunk[::-1])

# 4. Count the occurrence of each element from a list
'''
WAP to iterate a given list and count the
occurence of each element and create a dictionay to show the count of each element.
Given - sample_list = [11,45,8,11,23,45,23,45,89] 
'''

# Solution
sample_list = [11, 45, 8, 11, 23, 45, 23, 45, 89]

count_dict = {}

for item in sample_list:
    if item in count_dict:
        count_dict[item] += 1
    else:
        count_dict[item] = 1

print(count_dict)

# 5. Create a python set such it shows the element from both lists in a pair
'''
Given - first_list = [2,3,4,5,6,7,8] second_list = [4,9,16,25,36,49,64]
output - Result is {(6, 36), (8, 64), (4, 16), (5, 25), (3, 9), (7, 49), (2, 4)}
hint - use zip function inside set function  
'''

# Solution
# using loop
first_list = [2,3,4,5,6,7,8]
second_list = [4,9,16,25,36,49,64]
result = set()
for i in range(len(first_list)):
    result.add((first_list[i], second_list[i]))

print(result)


# using set() and zip() function
first_list  = [2, 3, 4, 5, 6, 7, 8]
second_list = [4, 9, 16, 25, 36, 49, 64]

result = set(zip(first_list, second_list))
print(result)

# 6. Find the intersection (common) of two sets and remove those elements from the first set
'''
Given - first_set = {23, 42, 65, 57, 78, 83, 29}
        second_set = {57, 83, 29, 67, 73, 43, 48}
output = {65, 42, 78, 23}
'''

# Solution
# Given sets
first_set = {23, 42, 65, 57, 78, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}

# Step 1: Find intersection
common_elements = first_set & second_set

# Step 2: Remove common elements from first_set
result = first_set - common_elements

print(result)

# short / Advanced way -
print(first_set - (first_set & second_set))


# 7. Check if one set is a subset or superset of another set. If found, delete all elements from that set
'''
Given -

first_set = {27, 43, 34}
second_set = {34, 93, 22, 27, 43, 53, 48}

output -
1. first set is subset of second set - True
2. second set is subset of first set - False
3. first set is super set of second set - False
4. second set is super set of first set = True
5. first set sset()
6. second set = {67, 73, 43, 48, 83, 57, 29}
'''

# Solution
# Given sets
first_set = {23, 42, 65, 57, 78, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}

# Find intersection
common_elements = first_set.intersection(second_set)

# Remove common elements from first_set
first_set.difference_update(common_elements)

print(first_set)

# Subset checks
print("first set is subset of second set -", first_set.issubset(second_set))
print("second set is subset of first set -", second_set.issubset(first_set))

# Superset checks
print("first set is super set of second set -", first_set.issuperset(second_set))
print("second set is super set of first set -", second_set.issuperset(first_set))

# Delete elements from subset
if first_set.issubset(second_set):
    first_set.clear()

if second_set.issubset(first_set):
    second_set.clear()

print("first set =", first_set)
print("second set =", second_set)

# 8. Iterate a given list and check if a given element exiata as a key's value in a dictionary. if not, delete it from the list
'''
Given -
roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
sample_dict = {'Jhon' : 47, 'Emma' : 69, 'Kelly' : 76, 'Jason' : 97}

output - 

after removing unwanted elements from list [47, 69, 76, 97]
'''

# Solution
roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
sample_dict = {'Jhon': 47, 'Emma': 69, 'Kelly': 76, 'Jason': 97}

# Extract dictionary values
dict_values = sample_dict.values()

# Filter list
result = [num for num in roll_number if num in dict_values]

print("after removing unwanted elements from list", result)

# 9. Get all values from the dictinary and add them to a list but don't add duplicates
'''
Given - 
speed = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 'June': 53, 'July': 54, 'Aug': 44, 'Sept': 54}
output - [47, 52, 44, 53, 54]
'''

# Solution
d1 = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 'June': 53, 'July': 54, 'Aug': 44, 'Sept': 54}
unique_d1_manual = []
for value in d1.values():
    if value not in unique_d1_manual:
        unique_d1_manual.append(value)
# Sort the list for consistent output order if desired
unique_d1_manual.sort()

print(f"Output : {unique_d1_manual}")

# 10. Remove duplicates from a list and create a tuple and find the minimum and maximum number
'''
Given - 
sample_list = [87, 45, 41, 65, 94, 41, 99, 94]
output - 
1. unique items [87, 45, 41, 65, 99]
2. tuple (87, 45, 41, 65, 99)
3. min: 41
4. max: 99
'''

# Solution
sample_list = [87, 45, 41, 65, 94, 41, 99, 94]

# 1. Remove duplicates and create a list of unique items
# Using set() automatically handles duplicate removal, then convert back to a list
unique_items = list(set(sample_list))

# Sort the list for ordered output if desired, though not strictly required by the prompt's output example
# unique_items.sort()


# 2. Create a tuple from the unique items
unique_tuple = tuple(unique_items)

# 3. Find the minimum number in the tuple
minimum_number = min(unique_tuple)

# 4. Find the maximum number in the tuple
maximum_number = max(unique_tuple)

# Print the results
print(f"1. unique items {unique_items}")
print(f"2. tuple {unique_tuple}")
print(f"3. min: {minimum_number}")
print(f"4. max: {maximum_number}")


# ============= COMPLETE ===========================






