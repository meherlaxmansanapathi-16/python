class Counter:
    def __init__(self, name):      
        self.name = name           
        self.count = 0             

    def update(self, value):       
        self.count += value

    def display(self):             
        print(f"{self.name}'s counter = {self.count}")



obj1 = Counter("Object 1")
obj2 = Counter("Object 2")
obj3 = Counter("Object 3")


obj1.update(5)
obj1.update(3)

obj2.update(10)

obj3.update(2)
obj3.update(4)
obj3.update(1)


obj1.display()
obj2.display()
obj3.display()
