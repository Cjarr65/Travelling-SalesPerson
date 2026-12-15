# Cody Jarrett
# Student ID: 011223483
# C950 - Data Structures and Algorithms 2
# 9/22/25

import csv
import datetime
from datetime import time

from HashTable import CreateHashTable
from Package import Package
import Truck

#open CSV files
#reads the distance.csv file
with open('distance.csv', newline='') as csvfile:
    csv_distance = csv.reader(csvfile, delimiter=',')
    csv_distance = list(csv_distance)

#read the package.csv file
with open('package.csv', newline='') as csvfile:
    csv_package = csv.reader(csvfile, delimiter=',')
    csv_package = list(csv_package)

#reads the address.csv file
with open('address.csv', newline='') as csvfile:
    csv_address = csv.reader(csvfile, delimiter=',')
    csv_address = list(csv_address)

#Create methods to manipulate data
#finds distance between two addresses
def distance_between(a, b):
    distance = csv_distance[a][b]
    if distance == '':
        distance = csv_distance[b][a]
    #returns a float value of the distance between two addresses
    return float(distance)

#retrieves address information from string
def extract_addr(address):
    for row in csv_address:
        if address in row[2]:
            return int(row[0])

#creates package object and loads it into hash table using package.csv
def load_package(filename, package_table):
    with open(filename, newline='') as info_package:
        package_data = csv.reader(info_package, delimiter=',')
        for package in package_data:
            p_id = int(package[0])
            p_addr = package[1]
            p_city = package[2]
            p_state = package[3]
            p_zip = package[4]
            p_deadline_time = package[5]
            p_weight = package[6]
            p_truck_id = package[8]
            p_status = 'At the Hub'

            pack = Package(p_id, p_addr, p_city, p_state, p_zip, p_deadline_time, p_weight, p_truck_id, p_status)

            package_table.insert(p_id, pack)
#Load trucks with packages
#Create truck objects 1, 2, 3, and manually loading packages to them
truck1 = Truck.Truck(1, 16, [1, 2, 4, 13, 14, 15, 16, 19, 20, 21, 22, 29, 30, 33, 34, 40],
                     18, 0.0, '4001 South 700 East', datetime.timedelta(hours=8))

truck2 = Truck.Truck(2, 16, [3, 5, 6, 8, 9, 10, 18, 25, 26, 28, 31, 32, 35, 36, 37, 38],
                     18, 0.0, '4001 South 700 East', datetime.timedelta(hours=9, minutes=5))

truck3 = Truck.Truck(3, 16, [7, 11, 12, 17, 23, 24, 27, 39],
                     18, 0.0, '4001 South 700 East', datetime.timedelta(hours=10, minutes=30))

#Use created methods to create and load hash table
#Creates hashtable
package_table = CreateHashTable()
#Inserts package data into hash table
load_package('package.csv', package_table)

#Create method to deliver packages
#method for delivering packages using nearest neighbor (greedy) algorithm.
#algorithm modified using https://www.geeksforgeeks.org/dsa/introduction-to-greedy-algorithm-data-structures-and-algorithm-tutorials/
def delivering_packages(truck):
    #Array for packages not delivered
    not_delivered = []
    for packageid in truck.packages:
        package = package_table.lookup(packageid)
        not_delivered.append(package)
    #Clears package list of truck
    truck.packages.clear()

    #Goes through list of undelivered packages until 0 are left
    #Inserts the closest package to current location into list one at a time
    while len(not_delivered) > 0:
        next_addr = 2000
        next_package = None
        for package in not_delivered:
            if distance_between(extract_addr(truck.address), extract_addr(package.address)) <= next_addr:
                next_addr = distance_between(extract_addr(truck.address), extract_addr(package.address))
                next_package = package
        #Inserts the closest package into the list
        truck.packages.append(next_package.id)
        #Removes same package from the undelivered list
        not_delivered.remove(next_package)
        #Adds mileage to truck total_miles
        truck.total_miles += next_addr
        #Updates truck's current address
        truck.address = next_package.address
        #Updates time for delivery by dividing the miles by the avg speed of truck
        truck.time += datetime.timedelta(hours=next_addr / 18)
        next_package.deliver_time = truck.time
        next_package.departure_time = truck.time_departure

#Use created method on truck objects to deliver packages
#Delivering package on trucks
delivering_packages(truck1)
delivering_packages(truck2)
#Ensures truck3 does not leave until one of the other trucks returns to the Hub
truck3.time_departure = min(truck1.time, truck2.time)
delivering_packages(truck3)

#Create UI to show user that package have been delivered 
# UI
class Main:

    print("-------------------")
    print("WGU Parcel Services")
    print("-------------------\n")
    #prints total mileage for all trucks
    print("Total Mileage for all trucks at the End of Day: ")
    truck_total = round(truck1.total_miles + truck2.total_miles + truck3.total_miles, 2)
    print(truck_total)

    #Menu options
    #asks user if they want to view all or one specific package
    print("Would you like to view all packages or a single package?")
    print("Type 'ALL' or 'SINGLE' to make your selection")


    text_input = input("> ")
    #prints package info for all packages in a selected time
    if text_input == "ALL" or  text_input == "all" or text_input == "All":
        try:
            #asks user to enter time in Military format
            print("Please enter a time (in Military time format) to view the status of one or more packages (HH:MM)")
            time_input = input("Enter your desired time here: ")
            #takes the hour and minute user inputs and splits it using the colon(:)
            (h, m) = time_input.split(':')
            #converts the time into int
            convert_timedelta = datetime.timedelta(hours=int(h), minutes=int(m))
            time_input: time = datetime.datetime.strptime(time_input, '%H:%M').time()

            # Selects packages with special conditions
            target_packages = [6, 25, 28, 32]
            t2_packages = [9]
            # prints all package info for a time before 9:05am
            if (time_input < time(9, 5)):
                try:
                    #looks up and prints all packages
                    for packageid in range(1, 41):
                        package = package_table.lookup(packageid)
                        package.stat_update(convert_timedelta)
                        # selects packages 6, 25, 28, 32 to show delayed in flight status
                        if packageid in target_packages:
                            package.status = 'Delayed in Flight'
                        # selects package 9 to show incorrect address
                        if packageid in t2_packages:
                            package.address = '300 State St'
                            package.zipcode = '84103'
                        print(str(package))

                except ValueError:
                    print("Invalid time")
            # prints all package info for a time greater than 9:05am but less than 10:20am
            elif time_input < time(10, 20):
                try:
                    #looks up and prints all packages
                    for packageid in range(1, 41):
                        package = package_table.lookup(packageid)
                        package.stat_update(convert_timedelta)

                        # selects package 9 to show incorrect address
                        if packageid in t2_packages:
                            package.address = '300 State St'
                            package.zipcode = '84103'
                        print(str(package))
                except ValueError:
                    print("Invalid time")
            #prints all package info for a time greater than 10:20am
            elif time_input > time(10, 20):
                try:
                    #looks up and prints all packages
                    for packageid in range(1, 41):
                        package = package_table.lookup(packageid)
                        package.stat_update(convert_timedelta)
                        print(str(package))
                except ValueError:
                    print("Invalid time")
            # closes program when encountering unknown input
            else:
                print('Unknown input: Closing the program')
                exit(0)
        # closes program when encountering unknown input
        except ValueError:
            print("Invalid input")
            exit(0)

#prints the information of a single package after user inputs 'single' and the package number
    elif text_input == 'SINGLE' or text_input == 'single' or text_input == 'Single':
        try:
            #asked user to input a desired time to view package infomation
            time_input = input("Enter your desired time here: ")
            (h, m) = time_input.split(':')
            convert_timedelta = datetime.timedelta(hours=int(h), minutes=int(m))
            time_input: time = datetime.datetime.strptime(time_input, '%H:%M').time()
            #packages with special information to be shown in UI
            target_packages = [6, 25, 28, 32]
            t2_packages = [9]
            print('Please enter the package ID of the package you want to view')
            text_input = input("> ")
            #prints selected package info out with a time before 9:05am
            if (time_input < time(9, 5)):
                try:
                    #looks up package based on user entered package ID
                    package = package_table.lookup(int(text_input))
                    package.stat_update(convert_timedelta)

                    # selects packages 6, 25, 28, 32 to show delayed in flight status
                    if int(text_input) in target_packages:
                        package.status = 'Delayed in Flight'
                    #selects package 9 to show incorrect address
                    if int(text_input) in t2_packages:
                        package.address = '300 State St'
                        package.zipcode = '84103'
                    print(str(package))

                except ValueError:
                    print("Invalid time")

            #print selected package info out for a time greater than 9:05am but less than 10:20am
            elif time_input < time(10, 20):
                try:
                    #looks up package based on user entered package ID
                    package = package_table.lookup(int(text_input))
                    package.stat_update(convert_timedelta)

                    # selects package 9 to show incorrect address
                    if int(text_input) in t2_packages:
                        package.address = '300 State St'
                        package.zipcode = '84103'
                    print(str(package))
                except ValueError:
                    print("Invalid time")

            #prints package info out when time is greater than 10:20am
            elif time_input > time(10, 20):
                try:
                    #looks up package based on user entered package ID
                    package = package_table.lookup(int(text_input))
                    package.stat_update(convert_timedelta)
                    print(str(package))
                except ValueError:
                    print("Invalid time")
            #closes program when encountering unknown input
            else:
                print('Unknown input: Closing the program')
                exit(0)
        # closes program when encountering unknown input
        except ValueError:
            print('Invalid input: Closing the program')
            exit(0)
    # closes program when encountering unknown input
    else:
        print('Unknown input: Closing the program')
        exit(0)
