import unittest,io,hashlib,copy
from PIL import Image
from strategy import *
from memory import VisualHistory

MOVE="0|+0.00,+0.00,+1.00,+4.00|+0.00,+0.00,+1.00,+0.00|+1.00"
STILL=MOVE.replace("+4.00","+0.00")
CLOSE=MOVE[:-4]+"0.00"
def r(z,g=1):return Reading(z,None,g)

class Tests(unittest.TestCase):
    def test_boundary(self):
        for key,mode in MODES.items():
            p=Schedule(key)
            readings=[r(15),r(8),r(4),r(4),r(5),r(3),r(6.01),r(3),r(15,.91),r(None,.91)]
            out=[p.choose(t,MOVE if i else "") for i,t in enumerate(readings)]
            self.assertEqual([i for i,(cap,e) in enumerate(out) if e],[0,2,7,8,9])
            self.assertEqual([i for i,(cap,e) in enumerate(out) if cap==192],[1,3,4,5,6] if mode.adaptive else [])
    def test_recovery(self):
        p=Schedule("adaptive512")
        p.choose(r(9))
        self.assertEqual(p.choose(r(9),MOVE,True),(512,["execution_error"]))
        self.assertEqual(p.choose(r(9),STILL)[0],192)
        self.assertIn("repeated_stationary",p.choose(r(9),STILL)[1])
        self.assertIn("partial_closure",p.choose(r(9,.4),CLOSE)[1])
        self.assertEqual(p.choose(r(9,.4),CLOSE),(512,["partial_closure"]))
        self.assertIn("missing_action",p.choose(r(9,.4),"broken")[1])
        self.assertIn("near_entry",p.choose(Reading(9,-2,.4),CLOSE)[1])
    def test_archive(self):
        im=io.BytesIO()
        Image.new("RGB",(64,48),(20,120,70)).save(im,"JPEG")
        by_mode={}
        for key,mode in MODES.items():
            mem=VisualHistory(key)
            seq=[]
            for step in range(3):
                old=copy.deepcopy(mem.past)
                msg,meta=mem.prepare(f"obs{step}",[io.BytesIO(im.getvalue()) for _ in range(3)])
                self.assertEqual(msg[:-1],old)
                self.assertEqual(meta["image_count"],3*(step+1))
                self.assertEqual(len(msg),2*step+1)
                self.assertEqual(mem.tokens,300 if mode.width==640 else 192)
                seq.append(meta["jpeg_sha256"])
                mem.commit(MOVE)
                self.assertEqual(mem.past[:-2],old)
            by_mode[key]=seq
        for w in (512,640):self.assertEqual(by_mode[f"fixed{w}"],by_mode[f"adaptive{w}"])
        self.assertNotEqual(by_mode["fixed512"],by_mode["fixed640"])
    def test_task_independence(self):
        import inspect
        self.assertEqual(list(inspect.signature(Schedule.choose).parameters),["self","obs","action","error"])
        self.assertEqual(list(inspect.signature(VisualHistory.prepare).parameters),["self","text","paths"])
if __name__=="__main__":unittest.main()
