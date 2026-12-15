#creates truck class
class Truck:
    def __init__(self, truck_id, capacity, packages, mph, total_miles, address, time_departure):
        self.truck_id = truck_id
        self.capacity = capacity
        self.mph = mph
        self.packages = packages
        self.total_miles = total_miles
        self.address = address
        self.time_departure = time_departure
        self.time = time_departure

    #str and repr methods to easily view truck info
    # __str__ function modified from https://www.pythontutorial.net/python-oop/python-__str__/
    def __str__(self):
        return f'Truck({self.truck_id}, {self.capacity}, {self.mph}, {self.packages}, {self.total_miles}, {self.address}, {self.time_departure})'

    # __repr__ function modified from https://www.pythontutorial.net/python-oop/python-__repr__/
    def __repr__(self):
        return f'Truck("{self.truck_id}", "{self.capacity}",  "{self.mph}", "{self.packages}", "{self.total_miles}", "{self.address}", "{self.time_departure}")'
