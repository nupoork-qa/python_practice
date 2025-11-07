
from oops import Calculator

class ChildImpl(Calculator):    #creating child class
      num2 = 200

      def __init__(self):
        Calculator.__init__(self, 2,10) #calling the parent constructor

      def getCompleteData(self):
       return self.num2 + self.num + self.summation()


obj = ChildImpl() 
print(obj.getCompleteData())
