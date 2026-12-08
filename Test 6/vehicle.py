from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def calculate_toll(self, persons):
        pass


class TwoWheeler(Vehicle):

    def calculate_toll(self, persons):
        toll = 20
        if persons > 2:
            toll += (persons - 2) * 10
        return toll


class ThreeWheeler(Vehicle):

    def calculate_toll(self, persons):
        toll = 30
        if persons > 3:
            toll += (persons - 3) * 20
        return toll


class FourWheeler(Vehicle):

    def calculate_toll(self, persons):
        toll = 40
        if persons > 4:
            toll += (persons - 4) * 40
        return toll


class HeavyVehicle(Vehicle):

    def calculate_toll(self, persons):
        toll = 60
        if persons > 6:
            toll += (persons - 6) * 100
        return toll