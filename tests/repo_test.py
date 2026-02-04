from datetime import date, time
import unittest

from domain.sedinta import Sedinta
from repos.SedinteRepo import SedinteRepo


class RepoTests(unittest.TestCase):
    def setUp(self):
        self.test_database = "data/test_database.csv"
        with open(self.test_database, "r") as f:
            self.original_content = f.read()

        self.repo = SedinteRepo(self.test_database)
        
    def testGetAll(self):
        sedinte = self.repo.get_all()
        count = len(sedinte)
        
        self.assertEqual(count, 1)
        self.assertEqual(sedinte[0].get_subiect(), "something1")
        
        
    def testAdd(self):
        new_sedinta = Sedinta(date(2000,5,5), time(12,00), "added", True)
        self.repo.add(new_sedinta)
        sedinte = self.repo.get_all()
        self.assertIn(new_sedinta, sedinte)
        
        
          
    def tearDown(self):
        # restore the testfile
        with open(self.test_database, "w") as f:
            f.write(self.original_content)
            