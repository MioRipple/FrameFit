from framefit import plan, interval, position, unique
from fractions import Fraction as F
import unittest
import json
from pathlib import Path
from random import Random


class Checks(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(Path(__file__).with_name('split.json').read_text())

    def test_split(self):
        self.assertEqual(plan(self.d)["positions"],
                         {"left": "83.00% 50.00%", "right": "98.00% 50.00%"})

    def test_exact_touch(self):
        self.d["views"]["right"][4] = 220
        self.assertEqual(plan(self.d)["position"], "94.00% 50.00%")

    def test_fixed_axis(self):
        self.d["views"]["left"][3] = 271
        self.assertEqual(plan(self.d)["blocked"], {"left": ["y"]})

    def test_transpose(self):
        d = dict(source=[900,1600], protected=[270,1000,630,1320],
                 views=dict(top=[900,600,0,60,0,0]))
        self.assertEqual(plan(d)["position"], "50.00% 83.00%")

    def test_collapsed_grid(self):
        self.assertEqual(plan(dict(source=[5,2], protected=[1,0,3,2],
                                   views=dict(tile=[2,2,0,0,0,0])))["result"], "need-precision")

    def test_bad_input(self):
        for k, v in [("source",[0,1]), ("source",[True,900]), ("views",{}),
                     ("protected",[1,2,0,3]), ("protected",[0,0,1601,5]),
                     ("views",{"x":[20,10,10,0,10,0]}), ("source",[1600.0,900])]:
            with self.assertRaises(ValueError):
                plan({**self.d, k:v})
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}', object_pairs_hook=unique)

    def test_independent_forward_oracle(self):
        # Enumerate every possible tick by projecting the two edges in integer space.
        rng = Random(1337)
        for _ in range(240):
            size, over = rng.randrange(3,95), rng.randrange(50)
            a,b = sorted(rng.sample(range(size+over+1),2))
            near,far = rng.randrange(size//2), rng.randrange(size//2)
            legal = [j for j in range(10001)
                     if near*10000 <= a*10000-j*over and b*10000-j*over <= (size-far)*10000]
            pair = interval(F(a), F(b), size, near, far, F(over))
            css = position([pair, (F(0), F(1))])
            if legal:
                self.assertEqual(F(css.split('%')[0])*100, legal[(len(legal)-1)//2])
            else:
                self.assertIsNone(css)


if __name__ == "__main__":
    unittest.main()
