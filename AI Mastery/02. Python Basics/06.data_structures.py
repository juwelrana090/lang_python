# List 
## Lists
##     What are Lists?
##     Creating Lists
##     Accessing Elements
##     Access by index
##     Negative indexing
##     Modifying Lists
##     Slicing Lists


number = [1, 2, 3, 4, 5]
# Accessing elements
print(number[0])  # Output: 1


fruits = ['apple', 'banana', 'cherry']
# Adding elements
fruits.append('orange')

mixed_list = [1, 'apple', 3.14, True]
print(mixed_list)  # Output: [1, 'apple', 3.14, True]



fruits.append('grape')
fruits.insert(1, 'kiwi')  # Insert 'kiwi' at index 1
print(fruits)  # Output: ['apple', 'kiwi', 'banana', 'cherry', 'orange', 'grape']


fruits.remove('banana')  # Remove 'banana' from the list
print(fruits)  # Output: ['apple', 'kiwi', 'cherry', 'orange', 'grape']

del fruits[2]  # Delete the element at index 2 ('cherry')
print(fruits)  # Output: ['apple', 'kiwi', 'orange', 'grape']

fruits.pop()  # Remove the last element ('grape')
print(fruits)  # Output: ['apple', 'kiwi', 'orange']


sliced_fruits = fruits[1:3]  # Get elements from index 1 to 2
print(sliced_fruits)  # Output: ['kiwi', 'orange']


# Tuples

# Creating a tuple
colors = ('red', 'green', 'blue')
print(colors)  # Output: ('red', 'green', 'blue')
single_element_tuple = ("yellow",)  # Note the comma

# Accessing elements in a tuple
print(single_element_tuple)  # Output: ('yellow',)

print(colors[0])  # Output: 'red'
print(colors[-1])  # Output: 'blue'

# Immutable nature of tuples
# colors[0] = 'purple'  # This will raise a TypeError






# git add . && git commit -m "Add list and tuple operations examples" && git push origin master && clear