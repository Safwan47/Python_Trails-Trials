import unittest

# 2. This is the function you want to test
def multiply(a, b):
    return a * b
def addition(a, b):
    return a + b
def bubtract(a,b):
    return a-b

# 3. You create a class to hold your tests
#    It MUST inherit from unittest.TestCase
class TestMathFunctions(unittest.TestCase):

    # 4. Each test is a method inside the class
    #    The method name MUST start with 'test_'
    def test_multiply(self):
        # 5. Instead of 'assert', you use special assertion methods
        #    self.assertEqual(a, b) checks if a == b
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-1, 5), -4)
        self.assertEqual(multiply(10, 0), 0)
    
    def test_addition(self):
        self.assertEqual(addition(2,3),5)
        self.assertEqual(addition(1,3),4)
        self.assertEqual(addition(6,3),9)
    
    def test_bubtract(self):
        self.asserte(bubtract(2,3),-1)
        self.assertEqual(bubtract(1,3),-2)
        self.assertEqual(bubtract(6,3),3)

# 6. This "magic" line finds and runs all the tests in this file
if __name__ == '__main__':
    unittest.main()