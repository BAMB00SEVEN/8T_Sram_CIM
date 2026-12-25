import sys, unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import run
import bench

class Test(unittest.TestCase):
    def test_ideal(self):
        x=np.linspace(0,1.8,18001)
        transfer=np.where(x<.9,1.8,0)
        self.assertTrue(np.allclose(run.butterfly(x,transfer,transfer),(.9,.9),atol=.0002))
    def test_no_bistability(self):
        x=np.linspace(0,1,1001)
        self.assertLess(max(run.butterfly(x,1-x,1-x)),1e-9)
    def test_shared(self):
        with self.assertRaises(ValueError): bench.compute('6T','cim_or',1,0,20,5)
        self.assertIn('.ic v(q0)={0*vs}',bench.compute('8T','cim_and',1,0,20,5))
    def test_incorrect_state(self):
        w={'q':[1.8],'b':[0.], 'i(vdd':[-1e-12]}
        self.assertFalse(run.measure(w,'8T','leak','0',1.8)['passed'])
if __name__=='__main__': unittest.main()
