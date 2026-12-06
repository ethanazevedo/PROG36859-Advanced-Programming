# Python Docstrings Doctest Logging - Exercises

"""
Given the provided Circle class below, finish all TODOs. Use the provided test function to test the class, the expected output is:
    2023-07-19 19:12:22,924 - DEBUG - Area calculated: 78.53981633974483
    == Logging Level: 10
    2023-07-19 19:12:22,927 - INFO - == Start testing...
    2023-07-19 19:12:22,927 - ERROR - abc is not a positive number
    == Error: Radius must be a number
    2023-07-19 19:12:22,928 - ERROR - -3.3 is not a positive number
    == Error: Radius must be positive
    2023-07-19 19:12:22,928 - DEBUG - Area calculated: 28.274333882308138
    Area of 3 is 28.274333882308138
    2023-07-19 19:12:22,929 - DEBUG - Area calculated: 34.21194399759284
    Area of 3.3 is 34.21194399759284
    2023-07-19 19:12:22,929 - INFO - == Testing Finished
*Note: the actual date and time will be different.
"""

import doctest, logging, math

class Circle:
    # TODO: insert docstrings and doctest to test a circle of radius 5 has an area 78.53981633974483

    def __init__(self, radius):
        # TODO: insert docstrings and error loggings to log error information before raising.
        
        if not isinstance(radius, float) and not isinstance(radius, int):
            raise TypeError('Radius must be a number')
        if radius < 0:
            raise ValueError('Radius must be positive')
        self.radius = radius

    def area(self):
        # TODO: insert docstrings and debug logging to log the area before returning
        
        area = math.pi * self.radius ** 2
        return area

# TODO: configure logging with basicConfig to set level (DEBUG) and format (time-level-message).

def test_circle():
    doctest.testmod()
    print('== Logging Level:', logging.root.level)
    logging.info('== Start testing...')
    values = ['abc', -3.3, 3, 3.3]
    for v in values:
        try:
            c1 = Circle(v)
            print(f'Area of {v} is {c1.area()}')
        except Exception as e:
            print('== Error:', e)
    logging.info('== Testing Finished')
    
test_circle()        
