#self keyword is mandatory for calling variable names into method
#instance and class variables have whole different purpose
#constructor name should be __init__
#new keyword is not required when you create object

class Calculator:
    num = 100 #class variables
    #defult constructor

    def __init__(self,a,b):
        self.first_number = a
        self.second_number = b
        print("I am called automatically when object is created.")

    def get_data(self):
        print("I am now execuying as method in classs.")

    def sumation(self):
        return self.first_number + self.second_number + Calculator.num

obj = Calculator(1,2) #syntax to crate objects in python
obj.get_data()
print(obj.sumation())

obj_1 = Calculator(3,4) #syntax to crate objects in python
obj_1.get_data()
print(obj_1.sumation())

