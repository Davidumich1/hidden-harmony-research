import unittest
from demo import minimum_on_grid,energy
class TestToyModel(unittest.TestCase):
    def test_aligned(self):
        e,p=minimum_on_grid(3,[(0,1,1),(1,2,1),(2,0,1)])
        self.assertAlmostEqual(e,-3)
    def test_frustration(self):
        e,p=minimum_on_grid(3,[(0,1,1),(1,2,1),(2,0,-1)])
        self.assertAlmostEqual(e,-1.5,places=6)
    def test_global_phase_invariance(self):
        edges=[(0,1,1),(1,2,-1),(2,0,1)]
        self.assertAlmostEqual(energy([.1,.2,.3],edges),energy([1.1,1.2,1.3],edges))
if __name__=="__main__": unittest.main()
