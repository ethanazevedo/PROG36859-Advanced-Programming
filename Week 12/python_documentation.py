
# 1. docstrings and doctest
# - docstrings: comments in triple quotes 
# - doctest: simple tests in docstrings

""" 
This module is for demos of the following topics:
1. docstrings and doctest
2. unittest
3. logging
"""

import doctest

def get_flags(nums):
  """
  This function takes a list of numbers, return a list of flags by 
  comparing each number with the average.

  Args:
      nums(list): a list of numbers

  Returns:
      list: a list of True and False

  Examples:
  >>> get_flags([])
  >>> get_flags([1, 2, 3, 4])
  [False, False, True, True]
  >>> get_flags(['xyz'])
  Traceback (most recent call last):
  ...
  TypeError: unsupported operand type(s) for +: 'int' and 'str'
  """
  if not nums: # len(nums) == 0
    return None 
  average = sum(nums) / len(nums)
  return [x > average for x in nums] # list of True and False

print(get_flags([]))
print(get_flags([3, 4, 6, 5, 2, 7, 1]))

# print(get_flags.__doc__)
# help(get_flags)
# run at terminal: python -m pydoc -w python_documentation to get .html document

# doctest.testmod(verbose=True)
# get_flags(['abc'])

# 2. unittest
# - built-in framework for unit testing
import unittest 

class TestGetFlagsFunction(unittest.TestCase):
  def setUp(self):
    self.empty= []
    self.valid_list = [1, 2, 3, 4, 5, 6]
    self.expected = [False, False, False, True, True, True]
    self.invalid = ['abc', 'xyz']

  def test_empty(self):
    result = get_flags(self.empty)
    self.assertIsNone(result, msg='Should be None')

  def test_valid_list(self):
    result = get_flags(self.valid_list)
    self.assertEqual(result, self.expected, msg='Wrong result')

  def test_invalid(self):
    with self.assertRaises(TypeError, msg='Should raise a type error'):
      get_flags(self.invalid)
    
# unittest.main()  

# 3. logging
# - track events occured during execution 

import logging 

# levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
print(logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL) # 10 20 30 40 50

logging.basicConfig(
  level=logging.DEBUG,
  format='%(levelname)s - %(asctime)s: %(message)s',
  datefmt='%Y-%m-%d %H:%M:%S'
)

logging.info('Somebody trying to download a song...')
ip_address = '192.168.100.101'
terminal = 'Andriod Phone'
target = 'sorry.mp3'
logging.warning(f'Customer from {ip_address} on {terminal} downloaded {target}')

# customized logger: 
# - one logger, multiple handler having own formatter
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

handler = logging.FileHandler('example.log')
formatter = logging.Formatter('[%(name)s] - %(levelname)s - %(asctime)s: %(message)s',
  datefmt='%m/%d/%Y %H:%M:%S'  
)
handler.setFormatter(formatter)
logger.addHandler(handler)

logger.debug('It seems something is wrong with our DB')
logger.error('One concurrent requests reach 1M, the speed becomes 0')

