import unittest
from main import calculate

class GrowDegreeTests(unittest.TestCase):
    def test_daily_and_cumulative(self):
        rows=[{"date":"2026-04-01","tmin":"8","tmax":"18"},{"date":"2026-04-02","tmin":"12","tmax":"22"}]
        out=calculate(rows,10)
        self.assertEqual(out[0]["gdd"],3.0)
        self.assertEqual(out[1]["cumulative_gdd"],9.0)
    def test_upper_cap(self):
        out=calculate([{"date":"2026-04-01","tmin":"10","tmax":"40"}],10,30)
        self.assertEqual(out[0]["gdd"],10.0)
    def test_bad_range(self):
        with self.assertRaises(ValueError): calculate([{"date":"2026-04-01","tmin":"20","tmax":"10"}],10)
if __name__=="__main__": unittest.main()
