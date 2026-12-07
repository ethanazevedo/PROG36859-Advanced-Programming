# Names: Ethan Azevedo, Simon Clifford, Lucas Mahler
# Class: PROG36859
# Assignment: Assignment #3
# Date: December 7th, 2026
# Program: assignment3_azevedo.py 

'''
Assignment 3.1 - Write a Student class in a way that, when using the tester function 
below to test it, the expected output is:
    123, Alex, [], {}
    234, Balex, [72.9, 91.3], {}
    345, Calex, [58.7, 83.4, 77.6, 65.5, 93.4], {}
    0.0, 82.1, 75.72
    [56.7, 78.9], {'phone': '+1-905-756-8321'}, +1-905-756-8321
    No contact info for phone, ealex_cool_2004
    +1-234-567-8901, No contact info for instagram
Insert your code to 'TODO'. Do not modify any provided code. 
'''

class Student:
    # TODO: write this class
    def __init__(self, sid, name, *marks, **contacts):
        self.sid = sid
        self.name = name
        self.marks = list(marks)
        self.contacts = contacts

    def average_mark(self):
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def get_contact(self, key):
        return self.contacts.get(key, f"No contact info for {key}")
    

def test_student():
    print('\n==== Part 1 ====') #separate the parts 

    s1 = Student(123, "Alex")
    print(s1.sid, s1.name, s1.marks, s1.contacts, sep=", ")
    
    s2 = Student(234, "Balex", 72.9, 91.3)
    print(s2.sid, s2.name, s2.marks, s2.contacts, sep=", ")
    
    s3 = Student(345, "Calex", 58.7, 83.4, 77.6, 65.5, 93.4)
    print(s3.sid, s3.name, s3.marks, s3.contacts, sep=", ")
    
    print(s1.average_mark(), s2.average_mark(), s3.average_mark(), sep=", ")
    
    s4 = Student(456, "Dalex", 56.7, 78.9, phone="+1-905-756-8321")
    print(s4.marks, s4.contacts, s4.get_contact("phone"), sep=", ")
    
    s5 = Student(567, "Ealex", email="ealex@sheridan.ca", instagram="ealex_cool_2004")
    print(s5.get_contact("phone"), s5.get_contact("instagram"), sep=", ")
    
    s6 = Student(678, "Falex", phone="+1-234-567-8901", home="101 Main St. Oakville ON")
    print(s6.get_contact("phone"), s6.get_contact("instagram"), sep=", ")
      
    
'''
Assignment 3.2 - This assignment has 5 TODOs as follows.

TODO#1: Write a SuperHero class that has three instance attributes: name, 
strength(0-10, 1 by default), and speed(0-10, 1 by default).
Also define the __repr__() method and __lt__() method in the class. 
The lt method is defined to compare two superheros based on their strength + speed. 

TODO#2: Given the json_data string below, load the json_data string using json.loads(). 
Use the loaded data to create a list of SuperHero objects, assign it to superheroes.
Print the superheroes. The expected output is:
    Dumb: Dumb 1 1
    [Spider-Man((7, 5)), Iron Man((9, 8)), Captain America((8, 6)), Thor((9, 7)), Hulk((10, 8))]
    
TODO#3: Now use sorted() to sort the list of superheros by name, strength, speed, 
and natural ordering(i.e. no key function), print the results.
The expected output is:
    Sort by name: [Captain America((8, 6)), Hulk((10, 8)), Iron Man((9, 8)), Spider-Man((7, 5)), Thor((9, 7))]
    Sort by strength: [Spider-Man((7, 5)), Captain America((8, 6)), Iron Man((9, 8)), Thor((9, 7)), Hulk((10, 8))]
    Sort by speed: [Spider-Man((7, 5)), Captain America((8, 6)), Thor((9, 7)), Iron Man((9, 8)), Hulk((10, 8))]
    Sort by nature: [Spider-Man((7, 5)), Captain America((8, 6)), Thor((9, 7)), Iron Man((9, 8)), Hulk((10, 8))]
    
TODO#4: Then, create a new list with each superhero's name capitalized, strength doubled, 
and speed tripled. Print the results. 
Complete this task twice: once using map() and once using a list comprehension.
The expected output is:
    Using map: [SPIDER-MAN((14, 15)), IRON MAN((18, 24)), CAPTAIN AMERICA((16, 18)), THOR((18, 21)), HULK((20, 24))]
    Using list comprehension: [SPIDER-MAN((14, 15)), IRON MAN((18, 24)), CAPTAIN AMERICA((16, 18)), THOR((18, 21)), HULK((20, 24))]

TODO#5: Finally, create a new list containing only the superheroes whose speed is 7 or greater.
Double the strength of each superhero in the new list. Keep the name and speed unchanged. 
Print the results. 
Complete this task twice: once using map() and filter(), and once using a list comprehension.    
The expected output is:
    Using map and filter: [Iron Man((18, 8)), Thor((18, 7)), Hulk((20, 8))]
    Using list comprehension: [Iron Man((18, 8)), Thor((18, 7)), Hulk((20, 8))]
    
Insert your code to 'TODO'. Do not modify any provided code.   
'''
class SuperHero:
    # TODO#1: write this class
    def __init__(self, name, strength = 1, speed = 1):
        self.name = name
        self.strength = strength
        self.speed = speed

    def __repr__(self):
        return f"{self.name}(({self.strength}, {self.speed}))"

    def __lt__(self, other):
        return (self.strength + self.speed) < (other.strength + other.speed)

    

import json

json_data = '''
[
    {"name": "Spider-Man", "strength": 7, "speed": 5},
    {"name": "Iron Man", "strength": 9, "speed": 8},
    {"name": "Captain America", "strength": 8, "speed": 6},
    {"name": "Thor", "strength": 9, "speed": 7},
    {"name": "Hulk", "strength": 10, "speed": 8}
]
'''

def test_superhero():
    print('\n==== Part 2 ====') #separate the parts 

    dumb = SuperHero("Dumb") # default strength and speed are 1
    print('Dumb:', dumb.name, dumb.strength, dumb.speed)
    
    superheroes = None
    # TODO#2: Load the json_data string using json.loads(). 
    #         Use the loaded data to create a list of SuperHero objects, assign it to superheroes.
    #         Print the superheroes.
    
    superheroes = [SuperHero(**hero) for hero in json.loads(json_data)]
    
    print(superheroes)
    superheroes_copy = superheroes.copy()
    
    # TODO#3: sort the list by name, strength, speed, and natural order, print the results
    print('\n')
    print("Sort by name:", sorted(superheroes, key=lambda h: h.name))
    print("Sort by strength:", sorted(superheroes, key=lambda h: h.strength))
    print("Sort by speed:", sorted(superheroes, key=lambda h: h.speed))
    print("Sort by nature:", sorted(superheroes))
    
    if superheroes != superheroes_copy: # check if the original list is modified
        print('Error: original list modified')
        
    # TODO#4: Create a new list with each superhero's name capitalized, strength doubled, 
    #       and speed tripled. Print the results. Complete this task twice: once using map() 
    #       and once using a list comprehension.
    print('\n')
    boosted_map = list(map(lambda h: SuperHero(h.name.upper(), h.strength * 2, 
                                               h.speed * 3), superheroes))
    print("Using map:", boosted_map)
    boosted_comp = [SuperHero(h.name.upper(), h.strength * 2, 
                              h.speed * 3) for h in superheroes]
    print("Using list comprehension:", boosted_comp)
    
         
    # TODO#5: Create a new list containing only the superheroes whose speed is 7 or greater.
    #         Double the strength of each superhero in the new list.
    #         Keep the name and speed unchanged. Print the results. Complete this task twice:
    #         once using map() and filter(), and once using a list comprehension.
    print('\n')
    fast_map_filter = list(map(
        lambda h: SuperHero(h.name, h.strength * 2, h.speed),
        filter(lambda h: h.speed >= 7, superheroes)
    ))
    print("Using map and filter:", fast_map_filter)
    fast_comp = [SuperHero(h.name, h.strength * 2, h.speed) for h in superheroes if h.speed >= 7]
    print("Using list comprehension:", fast_comp)

if __name__ == '__main__':
    test_student()     
    test_superhero()

