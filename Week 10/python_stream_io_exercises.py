# Python Stream IO - Exercises


# Exercise: 
#   - download a JSON file from: https://jsonplaceholder.typicode.com/todos, save it
#       to your computer as a text file. 
#   - define a class Todo to represent the JSON data. Use @dataclass
#   - write a function to load the file to a Python list of dictionary, 
#       then create a Python list of Todo objects from it.
#   - Create a dictionary to calculate the numbers of the user, the completed and not completed todos.
#       Print the dictionary. The dictionary is in format as:
#       {'users': <number_of_users>, 
#        'completed': <number_of_completed>>, 
#        'not completed': <number_of_not_completed>}
import json
from dataclasses import dataclass

@dataclass
class Todo:
  userId: int
  id: int
  title: str
  completed: bool

def load_todos(file_name: str) -> list[Todo]:
  # 1. Load the file to a Python list of dictionaries
  with open(file_name, 'r') as file:
    todos_dict = json.load(file)
  
  # 2. Create a Python list of Todo objects from it
  todos_list = []
  for data in todos_dict:
    todo = Todo(data['userId'], data['id'], data['title'], data['completed'])
    todos_list.append(todo)
    
  return todos_list

def analyze_todos(todos: list[Todo]):
  # Calculate unique users, completed, and not completed counts
  unique_users = set()
  completed_count = 0
  not_completed_count = 0

  for t in todos:
    unique_users.add(t.userId)
    if t.completed:
      completed_count += 1
    else:
      not_completed_count += 1

  summary = {
    'users': len(unique_users),
    'completed': completed_count,
    'not completed': not_completed_count
  }
  print(summary)

def exercise_1():
  todos = load_todos('file.txt')
  analyze_todos(todos)

exercise_1()


# Exercise: 
#   - create some data of type bool, int, float, string, list, and dictionary
#   - create some objects from a class Game(name, year, rate)
#   - serialize(dumps/dump) all data to strings and files 
#   - deserialize(loads/load) all data back from the strings and file

import json
from dataclasses import dataclass

@dataclass
class Game:
  name: str
  year: int
  rate: float

def exercise_2():
  # 1. Create data of basic Python types
  basic_data = {
    'is_active': True,                  # bool
    'count': 42,                        # int
    'score': 98.5,                      # float
    'message': 'Hello JSON',            # str
    'tags': ['python', 'stream', 'io'], # list
    'meta': {'version': 1, 'env': 'dev'}# dict
  }

  # 2. Create objects from Game(name, year, rate)
  games = [
    Game('Elden Ring', 2022, 9.6),
    Game('Portal 2', 2011, 9.5),
    Game('Hades', 2020, 9.3)
  ]

  # Combine everything into one structure (convert Game objects to dicts via vars())
  payload = {
    'basic_data': basic_data,
    'games': [vars(g) for g in games]
  }

  # 3. Serialize to string (dumps) and file (dump)
  json_str = json.dumps(payload, indent=2)
  print('Serialized String:\n', json_str)

  with open('games_data.json', 'w') as file:
    json.dump(payload, file, indent=2)

  # 4a. Deserialize back from string (loads)
  from_str = json.loads(json_str)
  games_from_str = [
    Game(g['name'], g['year'], g['rate']) for g in from_str['games']
  ]
  print('\nDeserialized from string:', from_str['basic_data'])
  print('Games from string:', games_from_str)

  # 4b. Deserialize back from file (load)
  with open('games_data.json', 'r') as file:
    from_file = json.load(file)
    
  games_from_file = [
    Game(g['name'], g['year'], g['rate']) for g in from_file['games']
  ]
  print('\nDeserialized from file:', from_file['basic_data'])
  print('Games from file:', games_from_file)

exercise_2()