
class Dyremad:
    def __init__(self, pid, name, brand, weight):
        self.pid = pid
        self.name = name
        self.brand = brand
        self.weight = weight

    def __str__(self):
        return f'Pid: {self.pid} Name: {self.name} Brand: {self.brand} Weight: {self.weight}'

    def __repr__(self):
        return self.__str__()

