from oops_demo import Calculator

class ChildImp(Calculator):
    num_2 = 200

    def __init__(self):
        Calculator.__init__(self, 2, 10)

    def get_complete_data(self):
        return self.num_2 +  self.num + self.sumation()


obj = ChildImp()
print(obj.get_complete_data())