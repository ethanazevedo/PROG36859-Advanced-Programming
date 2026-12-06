import random 
from dataclasses import dataclass

nums = [random.randint(0, 100) for _ in range(20)]
print(nums)
colors = ['red', 'green', 'blue', 'yellow', 'black', 'grey']
dict1 = {i+1: colors[i] for i in range(len(colors))}
print(dict1)

@dataclass 
class Circle:
  radius: int 
  color: str 

  def __lt__(self, other): # same as Cpp bool operator<(const ...)
    return self.radius < other.radius

circles = [Circle(random.randint(1, 20), random.choice(colors)) for _ in range(20)]
print(circles)

# 1. sorting
lst = [5, 2, 3, 1, 4]
lst.sort()
print(lst) # lst is changed

print(sorted(nums), sorted(colors)) # return new list
print(sorted(dict1))
print(sorted(circles)) # __lt__

# key arg
print(sorted(colors, key=len))
print(sorted(colors, key=lambda c: len(c)))
print(sorted(dict1, key=lambda k: dict1[k])) # sorted by values
print(sorted(circles, key=lambda c: c.color))
print(sorted(circles, key=lambda c: (c.color, c.radius))) # tuple to break tie

# 2. mapping and filtering
# - Note: same things can be done using comprehension
print('-'*40)
print(nums, colors)

print(list(map(lambda x: x**2, nums))) # map(function, sequence)
print([x**2 for x in nums]) # comprehension
print(list(map(lambda c: (c.upper(), len(c)), colors)))
print([(c.upper(), len(c)) for c in colors])
print(list(map(lambda c: Circle(c.radius * 2, c.color.title()), circles)))
print([Circle(c.radius*2, c.color.title()) for c in circles])

print(list(filter(lambda n: n % 2 == 0, nums))) # filter(function, sequence)
print([x for x in nums if x % 2 == 0])
print(list(filter(lambda c: 'r' in c, colors)))
print([c for c in colors if 'r' in c])
print(list(filter(lambda c: c.radius < 10, circles)))
print([c for c in circles if c.radius < 10])

print(list(map(lambda c: Circle(c.radius * 2, c.color),
              filter(lambda c: c.radius < 10, circles)))) # use map with filter
print([Circle(c.radius*2, c.color) for c in circles if c.radius < 10])

