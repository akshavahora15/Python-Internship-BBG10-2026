class Bird:
    def fly(self):
        print("Bird is flying with wings")

class Airplane:
    def fly(self):
        print("Airplane is flying with engine")

class Drone:
    def fly(self):
        print("Drone is flying with remote control")

def make_it_fly(flying_object):
    flying_object.fly()

make_it_fly(Bird())
make_it_fly(Airplane())
make_it_fly(Drone())