import unittest

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return True

class TestSetAgeFunction(unittest.TestCase):
    
    def test_positive_age(self):
        self.assertTrue(set_age(25))

    def test_negative_age_raises_error(self):
        # This test PASSES if a ValueError is raised inside the 'with' block
        with self.assertRaises(ValueError):
            set_age(-10)

if __name__ == '__main__':
    unittest.main()