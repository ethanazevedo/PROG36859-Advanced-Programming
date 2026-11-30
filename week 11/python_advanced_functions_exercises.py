# Python Advanced Functions - Exercises
# From FOPP Ch15

# Exercise 1:
# Write a function called str_mult that takes in a required string parameter and 
# an optional integer parameter. The default value for the integer parameter should be 3. 
# The function should return the string multiplied by the integer parameter.

def str_mult(s, n=3):
  return s * n

# Exercise 2:
# Define a function called multiply. It should have one required parameter, a string. 
# It should also have one optional parameter, an integer, named mult_int, with a default 
# value of 10. The function should return the string multiplied by the integer. 
# (i.e.: Given inputs “Hello”, mult_int=3, the function should return “HelloHelloHello”)

def multiply(s, mult_int=10):
  return s * mult_int

# Exercise 3:
# Currently the function is supposed to take 1 required parameter, and 2 optional parameters, 
# however the code doesn’t work. Fix the code so that it passes the test. 
# This should only require changing one line of code.

def waste(mar, var = "Water", marble = "type"):
    final_string = var + " " + marble + " " + mar
    return final_string


# Exercise 4:
# Write a function, test, that takes in three parameters: a required integer, an optional 
# boolean whose default value is True, and an optional dictionary, called dict1, whose 
# default value is {2:3, 4:5, 6:8}. If the boolean parameter is True, the function should 
# test to see if the integer is a key in the dictionary. The value of that key should 
# then be returned. If the boolean parameter is False, return the boolean value “False”.   

def test(num, flag=True, dict1={2:3, 4:5, 6:8}):
    if(flag == True):
        if num == dict1:
            return dict1[num]
    else:
        return False
    
    
# Exercise 5:
# Re-write the function below using lambda notation:
def last_char(s):
    return s[-1]

last_char = lambda s: s[-1]





































