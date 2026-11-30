
# Parameters VS. Arguments
# - parameter: placeholder in function definition
# - argument: value used to call a function
# - Sometimes interchangable

def hello(name): # name is a parameter
  print(f'Hello {name}!')

hello('Jack') # 'Jack' is an argument

# 1. Parameters
# - required and optional (has a default value)

def area(width, length): # required parameters
  return width * length 

print(area(3.3, 4.4))

def greet(name, msg='Hello'): # name is required, msg is optional
  print(f'{msg}, {name}')

greet('Alex', 'Good morning')
greet('Bob')

class Circle:
  def __init__(self, x, y, radius=1.0, color='black'): # two required, two optional
  # def __init__(self, x=0, y, radius=1.0, color='black'): # error
    self.x, self.y, self.radius, self.color = x, y, radius, color 

c1 = Circle(0, 0, 3.3) 

# Note1: optional comes after required
# Note2: mutable default value (common problem)
#   - initialized once at first call

import random 

def get_random(num, mini=0, maxi=100, rslt=[]): # [] is mutable
  for _ in range(num):
    rslt.append(random.randint(mini, maxi))
  return rslt

l1 = [2, 3, 5, 7]
get_random(10, 5, 50, l1)
print(l1)

l2 = get_random(10, 100, 200)
print(l2)
l3 = get_random(10, 100, 200)
print(l3) # length is 20, not 10!


# 2. Arguments
# - positional arguments: passing by position
# - keyword arguments: passing by name 

def introduce(name, age, city):
  print(f'My name is {name}, I am {age} from {city}')

introduce('Jack', 18, 'Oakville') # positional arguments
introduce(city='Toronto', name='Alex', age=21) # keyword arguments

def order_coffee(size, sugar=1, milk=True):
  print(f'Your order: size={size}, sugar={sugar}, milk={milk}')

order_coffee('large', 3, False)
order_coffee(sugar=0, size='small')
order_coffee('medium', milk=False)

# Note: keyword comes after positional
# order_coffee(size='small', sugar=2, False) # Error

# general form
def product(id, name, /, price, quantity, *, year, maker):
  # id and name: positional only
  # price and quantity: positional or keyword
  # year and maker: keyword only
  print(id, name, price, quantity, year, maker)

product(1001, 'iPhone', 3344.55, quantity=100, maker='Apple', year=2027)

# 2.1 arbitrary positional arguments: *args

def statistics(n1, n2, n3, n4):
  return sum([n1, n2, n3, n4]), sum([n1, n2, n3, n4]) / 4, min([n1, n2, n3, n4]), max([n1, n2, n3, n4])

print(statistics(11, 33, 22, 55))

def sales(*payments):
  print(payments, type(payments)) # packing into a tuple 
  if len(payments) == 0:
    return 0.0 * 4
  return sum(payments), sum(payments) / len(payments), min(payments), max(payments)

print(sales(1.1, 2.2, 3.3, 4.4, 5.5))
print(sales(1.23, 4.56))
print(sales(5, 2, 6, 7, 3, 4, 9, 8, 11))

def calculate_total(discount, *costs):
  return sum(costs) * (1 - discount / 100)

print(calculate_total(15, 3.3, 4.4, 5.5, 6.6))

# packing/unpacking (*) used in calling

def distance(x1, y1, x2, y2):
  return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

points = [(1, 2, 3, 4), (11, 22, 33, 44), (12, 23, 34, 45)]
for pair in points:
  print(distance(*pair)) # unpack

# 2.2 arbitrary keyword arguments: **kwargs

def open_account(**kwargs):
  print(kwargs, type(kwargs)) # packing into a dict 
  name = kwargs.get('name', 'Unknown')

open_account(name='Jack', age=21)
open_account(firstname='Bob', email='bob@example.com', phone='+1-905-123-4567')

def student_reg(name, age, *hobbies, **contacts):
  print(name, age, hobbies, contacts)

student_reg('Anna', 17, 
            'Music', 'Travel', 'Karate', 
            email='anna@anna.com', phone='123-456-7890', discord='PinkPrincess', instgram='CoolGirl')

# 3. Lambda
# - small anonymous function not defined using def 
# - like in Cpp: [capture_list](parameters) {body}
# - syntax: lambda parameter : body

f1 = lambda x : x ** 2 
print(f1(11))

(lambda msg: print(msg))('Hello world!')

f2 = lambda x=1, y=2 : x + y 
print(f2(11, 22))

