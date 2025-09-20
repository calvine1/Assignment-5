# Base class
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        return f"I am {self.name} from {self.origin}, and I wield the power of {self.power}!"

    def use_power(self):
        return f"{self.name} uses {self.power} to save the day!"

# Subclass with inheritance and encapsulation
class FlyingHero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.__flight_speed = flight_speed  # Encapsulated attribute

    def use_power(self):
        return f"{self.name} soars through the sky at {self.__flight_speed} km/h using {self.power}!"

    def get_flight_speed(self):
        return self.__flight_speed