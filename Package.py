from datetime import timedelta
#creates package class
class Package:
    def __init__(self, id, address, city, state, zipcode, deadline_time, weight, truck_id, status):
        self.id = id
        self.address = address
        self.city = city
        self.state = state
        self.zipcode = zipcode
        self.deadline_time = deadline_time
        self.weight = weight
        self.status = status
        self.truck_id = truck_id
        self.time_departure = None
        self.deliver_time = None

    #str and repr methods to easily view package info
    #__str__ function modified from https://www.pythontutorial.net/python-oop/python-__str__/
    def __str__(self):
        return (f'Package({self.id}, {self.address}, {self.city}, {self.state}, {self.zipcode}, {self.deadline_time}, '
                f'{self.weight}, {self.truck_id}, {self.deliver_time}, {self.status})')
    #__repr__ function modified from https://www.pythontutorial.net/python-oop/python-__repr__/
    def __repr__(self):
        return (f'Package("{self.id}, "{self.address}", "{self.city}", "{self.state}", "{self.zipcode}", '
                f'"{self.deadline_time}", "{self.weight}", "{self.truck_id}", "{self.status}")')

    #creates method to update the status of the package based on the time
    def stat_update(self, convert_timedelta):
        #if the delivery time is less than the time entered sets status to 'Delivered'
        if self.deliver_time < convert_timedelta:
            self.status = 'Delivered'
        #if delivery time is greater than time entered sets status to 'En Route'
        elif self.deliver_time > convert_timedelta:
            self.status = 'En Route'
        #otherwise status is set to 'At the Hub'
        else:
            self.status = 'At the Hub'

