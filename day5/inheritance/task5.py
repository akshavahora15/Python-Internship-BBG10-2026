class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

class SportsCar(Car):
    def __init__(self, brand, model, top_speed):
        super().__init__(brand, model)
        self.top_speed = top_speed

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Top Speed: {self.top_speed} km/h")

s = SportsCar("Ferrari", "488 GTB", 330)
s.display_info()