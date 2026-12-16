import unittest
from schedule import MotionSchedule
from replay import episode

class Tests(unittest.TestCase):
    def test_causality(self):
        pts = [(i,0,0) for i in range(14)]
        commands = [False]*10 + [True]*4
        c = episode(pts, commands)
        self.assertEqual((c["events"],c["hits"],c["high"]),(1,0,10))
        self.assertEqual(c["matched_expected"],0)
        shifted = pts[:9] + [(i-0.5,0,0) for i in range(9,14)]
        c = episode(shifted, commands)
        self.assertEqual((c["hits"],c["extra"],c["forced_hits"]),(1,1,0))
        self.assertAlmostEqual(c["matched_expected"],1/3)
        self.assertEqual(c, episode([(x*10+8,y,z) for x,y,z in shifted], commands))

    def test_history(self):
        schedule = MotionSchedule()
        for i in range(9):
            self.assertEqual(schedule.choose((i,0,0),False)[0],512)
        self.assertEqual(schedule.choose((9,0,0),False),(192,[]))
        self.assertEqual(schedule.choose((10,0,0),True),(512,["command_changed"]))
        self.assertEqual(schedule.choose((11,0,0),True,True),(512,["execution_error"]))
        self.assertEqual(schedule.choose((12,0,0),None),(512,["missing_command"]))
        with self.assertRaises(ValueError):
            schedule.choose((float("nan"),0,0))

if __name__ == "__main__":
    unittest.main()
