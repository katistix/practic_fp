import unittest

from repos.SedinteRepo import SedinteRepo


class ServiceTest(unittest.TestCase):
    def setUp(self):
        self.test_database = "data/test_database.csv"
        with open(self.test_database, "r") as f:
            self.original_content = f.read()

        self.repo = SedinteRepo(self.test_database)
        
    
        
    def tearDown(self):
        # restore the testfile
        with open(self.test_database, "w") as f:
            f.write(self.original_content)
            