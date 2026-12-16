import sys
sys.path.insert(0, "src")
from parkpulse import *


# Current Utilization, tests for invalid values of capacity/riders (none, negatives, strings)

def test_utilization_invalid():
    capacity = 24
    riders = "24"
    assert calculate_utilization(riders, capacity) == None

def test_utilization_max():
    pass 

def test_utilization_pass():
    pass 


# Check Eligibility, tests for invalid values and for several rides 
def test_eligibility():
    pass


# Join Queue, tests for invalid values, returns correct amount of visitors in queue when updated
def test_queue():
    pass


# is_open: tests for invalid values in is_open, defaults to false if not + ensure queue is not updated (people can join queue, but not get on ride)
def test_opening_status():
    pass


# run_menu: doesnt get stuck in infinite loop

def test_run_menu():
    pass

def test_suite():
    # put test functions here
    print('all tests run! :)')
    return

print(ride_name)