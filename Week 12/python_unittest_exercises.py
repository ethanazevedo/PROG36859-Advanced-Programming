# Python Unittest - Exercises

import math, unittest
from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, color):        
        if not isinstance(color, str):
            raise TypeError('Invalid color')
        self.color = color
    @abstractmethod
    def get_area(self):
        pass

class Circle(Shape):
    def __init__(self, color='red', radius=1.0):
        Shape.__init__(self, color)    
        if not isinstance(radius, float) and not isinstance(radius, int):
            raise TypeError('Invalid radius type')
        if radius < 0:
            raise ValueError('Radius canot be negative')
        self.radius = radius
    def get_area(self):
        return round(math.pi * self.radius ** 2, 2)
    def __str__(self):
        return f'Circle({self.color}, {self.radius})'

class TestCircle(unittest.TestCase):
    # TODO: write the following unit test cases for the Circle class
    # 1. the area method is implemented correctly (e.g. for radius 3.3, area is 34.21)
    # 2. the default values for color and radius are 'red' and 1.0
    # 3. a TypeError will raise in __init__ when the color is not a string
    # 4. a TypeError will raise in __init__ when the radius is not a number
    # 5. a ValueError will raise in __init__ when the radius is negative
    # 6. a valid Circle object is an instance of the Shape class (i.e. inheritance)
    # 7. the __str__ returns a string in an expected format, like Circle(red, 3.3)

    # Expected output:
    # test_circle_area (__main__.TestCircle.test_circle_area) ... ok
    # test_circle_init_default (__main__.TestCircle.test_circle_init_default) ... ok
    # test_circle_init_invalid_color_type (__main__.TestCircle.test_circle_init_invalid_color_type) ... ok
    # test_circle_init_invalid_radius_type (__main__.TestCircle.test_circle_init_invalid_radius_type) ... ok
    # test_circle_init_invalid_radius_value (__main__.TestCircle.test_circle_init_invalid_radius_value) ... ok
    # test_circle_instance_inheritance (__main__.TestCircle.test_circle_instance_inheritance) ... ok
    # test_circle_str (__main__.TestCircle.test_circle_str) ... ok    


if __name__ == '__main__':
    unittest.main(verbosity=2) 