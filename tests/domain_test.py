from datetime import date,time
import unittest
from domain.sedinta import Sedinta

class DomainTests(unittest.TestCase):
    def testDomain(self):
        data = date(2000,12,30)
        ora = time(10,50)
        subiect = "subiect"
        extraordinara = False
        
        sedinta = Sedinta(data, ora,subiect, extraordinara)
        
        self.assertEqual(sedinta.get_data(), data)
        self.assertEqual(sedinta.get_ora(), ora)
        self.assertEqual(sedinta.get_subiect(), subiect)
        self.assertEqual(sedinta.get_extraordinara(), extraordinara)
        