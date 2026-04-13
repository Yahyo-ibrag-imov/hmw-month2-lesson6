class Transport:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
    
    def move(self):
        print(f"{self.name} движется со скоростью {self.speed} км/ч")


class Car(Transport):
    def move(self):
        print(f"{self.name} едет по дороге со скоростью {self.speed} км/ч")


class Plane(Transport):
    def move(self):
        print(f"{self.name} летит по воздуху со скоростью {self.speed} км/ч")


class Boat(Transport):
    def move(self):
        print(f"{self.name} плывет по воде со скоростью {self.speed} км/ч")



car = Car("BMW", 180)
plane = Plane("Boeing 747", 900)
boat = Boat("Яхта", 40)


transports = [car, plane, boat]

for transport in transports:
    transport.move()
