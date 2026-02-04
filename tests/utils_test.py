import unittest
from datetime import date, time
from utils.date_utils import is_tomorrow


class UtilsTest(unittest.TestCase):
    def testIsTomorrow(self):
        acum = date(year=2000, month=1,day=1)
        
        date1 = date(year=2000, month=1,day=2)
        self.assertTrue(is_tomorrow(acum, date1))
        