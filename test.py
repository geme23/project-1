from main import ts
import unittest
class testTS(unittest.TestCase):
 def test_simple(self):
  self.assertEqual(ts([2,4,1,5],3),[0,2])
  self.assertEqual(ts([1,5,8],6),[0,1])
  self.assertEqual(ts([3,8,5,7],15),[1,3])
  self.assertEqual(ts([-15,3,4],-11),[0,2])
def test_error(self):
  self.assertEqual(ts([0.7,3,5],4),'Это не целое число')
  self.assertEqual(ts([20,2.5,5,10],25),'Это не целое число')
  self.assertEqual(ts([6,3,0.2,],1),'Это не целое число')
  if __name__=='__main__':
      unittest.main()