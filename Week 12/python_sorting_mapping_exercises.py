# Python Sorting Mapping - Exercises
# From FOPP Ch16, Ch23

# ==== Sorting

# Exercise 1:
# You will be sorting the following list by each element’s second letter, a to z. 
# Create a function to use when sorting, called second_let. It will take a string 
# as input and return the second letter of that string. Then sort the list, create 
# a variable called sorted_by_second_let and assign the sorted list to it. Do not use lambda.
ex_lst = ['hi', 'how are you', 'bye', 'apple', 'zebra', 'dance']


# Exercise 2:
# Below, we have provided a list of strings called nums. Write a function called 
# last_char that takes a string as input, and returns only its last character. 
# Use this function to sort the list nums by the last digit of each number, 
# from highest to lowest, and save this as a new list called nums_sorted.
nums = ['1450', '33', '871', '19', '14378', '32', '1005', '44', '8907', '16']


# Once again, sort the list nums based on the last digit of each number from 
# highest to lowest. However, now you should do so by writing a lambda function. 
# Save the new list as nums_sorted_lambda.


# Exercise 3:
# Write code to switch the order of the winners list so that it is now A to Z by 
# last name. Assign this list to the variable z_winners.
winners = ['Alice Munro', 'Alvin E. Roth', 'Kazuo Ishiguro', 'Malala Yousafzai', 'Rainer Weiss', 'Youyou Tu']


# Exercise 4:
# The dictionary, medals, shows the medal count for six countries during the 
# Rio Olympics. Sort the country names so they appear alphabetically. 
# Save this list to the variable alphabetical.
medals = {'Japan':41, 'Russia':56, 'South Korea':21, 'United States':121, 'Germany':42, 'China':70}


# Given the same dictionary, medals, now sort by the medal count. Save the three 
# countries with the highest medal count to the list top_three.
medals = {'Japan':41, 'Russia':56, 'South Korea':21, 'United States':121, 'Germany':42, 'China':70}


# Exercise 5:
# Sort the following dictionary’s keys based on the value from highest to lowest. 
# Assign the resulting value to the variable sorted_values.
dictionary = {"Flowers": 10, 'Trees': 20, 'Chairs': 6, "Firepit": 1, 'Grill': 2, 'Lights': 14}


# ==== Map and Filter

# Exercise 1:
# Using map, create a list assigned to the variable greeting_doubled that doubles 
# each element in the list lst.
lst = [["hi", "bye"], "hello", "goodbye", [9, 2], 4]


# Exercise 2:
# Below, we have provided a list of strings called abbrevs. Use map to produce a 
# new list called abbrevs_upper that contains all the same strings in upper case.
abbrevs = ["usa", "esp", "chn", "jpn", "mex", "can", "rus", "rsa", "jam"]


# Exercise 3: 
# Write code to assign to the variable filter_testing all the elements in 
# lst_check that have a 'w' in them using filter.
lst_check = ['plums', 'watermelon', 'kiwi', 'strawberries', 'blueberries', 'peaches', 'apples', 'mangos', 'papaya']


# Exercise 4: 
# Write equivalent code using map instead of the manual accumulation below and 
# assign it to the variable test.
things = [3, 5, -4, 7]

accum = []
for thing in things:
    accum.append(thing+1)
print(accum)


# Exercise 5: 
# Use manual accumulation to define the lengths function below.
def lengths(strings):
    """lengths takes a list of strings as input and returns a list of numbers that are the lengths
    of strings in the input list. Use manual accumulation!"""
    # fill in this function's definition to make the test pass.
   

# Now define lengths using map instead.
    
    
# Now define lengths using a list comprehension instead.


# Exercise 6: 
# Write a function called positives_Acc that receives list of numbers as the input 
# (like [3, -1, 5, 7]) and returns a list of only the positive numbers, 
# [3, 5, 7], via manual accumulation.
things = [3, 5, -4, 7]

    
# Write a function called positives_Fil that receives list of things as the input 
# and returns a list of only the positive things, [3, 5, 7], using the filter function.


# Write a function called positives_Li_Com that receives list of things as the 
# input and returns a list of only the positive things, [3, 5, 7], using the list comprehension.
