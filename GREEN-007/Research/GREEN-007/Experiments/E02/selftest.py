"""Internal smoke tests only. Synthetic inputs do not enter the E02 test set."""
import score as s
import csv, io
from pathlib import Path
from unittest import TestCase
C=TestCase()
T=s.TH
C.assertTrue(s.decide(T-1,T))
C.assertTrue(s.decide(T,T))
C.assertFalse(s.decide(T+1,T+1))
with C.assertRaises(ArithmeticError): s.decide(T,T+1)
C.assertEqual(s.absolute(-5,7),(0,7))
C.assertEqual(s.absolute(-5,-1),(1,5))
C.assertEqual(s.absolute(4,5),(4,5))
C.assertEqual(s.PH,s.PL+1)
C.assertEqual(s.P,15910000360709)
C.assertEqual(s.Q,38875178497725)
C.assertEqual(s.F(s.NUM,s.DEN),s.F('2.5714474995'))
# Rows here are harness fixtures only, outside E02. The second fixture
# was chosen in E01 before the new data, not for estimating passes.
for tag in ('A','B'):
    def compute(rows):
        return s.evaluate(rows,tag,csv.writer(io.StringIO()),csv.writer(io.StringIO()))
    blank=compute([])
    C.assertEqual((blank['triples'],blank['passes'],blank['first_failure'],blank['worst']),(0,0,None,None))
    pair=compute([(3,3,1,2),(4,4,1,3)])
    C.assertEqual(pair['first_failure']['x'],3)
    p=compute([(1176762,15895929,6518631,9377298)])
    C.assertEqual(p['triples'],1)
    if tag=='A':
        C.assertEqual(p['passes'],1)
        C.assertLess(abs(float(p['worst']['deviation_rad'])-0.025688810200),1e-12)
# Verify earliest tie in the helper, with duplicated component value.
a={'t':7,'l':1,'h':2,'x':30}
b={'t':7,'l':1,'h':2,'x':40}
C.assertIs(s.largest([a,b]),a)
print('PASS inclusive boundary, uncertain interval rejection, absolute intervals, constants, empty set, earliest failure and tie, E01 fixture')
