class veichles():
    def __init__(self , milage , horsepower):
        self.milage = milage
        self.horsepower = horsepower

    def show_traits(self):
        print("the cars milage is " , self.milage)
        print("The cars horsepower is " , self.horsepower)

class cars(veichles):
    def __init__(self, milage, horsepower , usage):
        self.milage = milage
        self.horsepower = horsepower
        self.usage = usage
        super().__init__(milage, horsepower)


    def show_traits(self):
            print("the cars milage is " , self.milage)
            print("The cars horsepower is " , self.horsepower)
            print("The cars usage is " , self.usage)

    def type(self , types):
        self.types = types

car = cars(1200 , 330 , 1000)
print(car)