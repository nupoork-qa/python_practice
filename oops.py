#classes are user defined blueprint or prototype
#class have method, variable, instance variable ,constructor

#declaring class use class keyword
#there are two types of variable class & instance

#self keyword is mandatory for calling var names into method
#instance and class have whole diffrent purpose
#new keyword is not required when you create object


class Calculator:
    num = 100 #class varibale
    #default constructor

    #to create concstructor use init keyword

    def __init__(self, a ,b):
        self.firstnum = a
        self.secondnum = b
    #     print("i am called automatically when object is created")
    # print("i am called whgen object is created")


    def getData(self):
        
        print(" Class code example")

        #creating method
    def summation(self):
        return self.firstnum + self.secondnum + self.num

obj = Calculator(2,3)  #syntax to create objects i python
obj.getData() # calling the function
print(obj.summation())    # calling the variable   

obj = Calculator(3,3)  #syntax to create objects i python
obj.getData() # calling the function
print(obj.summation())    # calling the variable   