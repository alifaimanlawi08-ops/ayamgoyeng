# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes(hour,minute):
    minutes = hour * 60 + minute
    return minutes_parked

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours1 = math.ceil((minutes_parked - 60) / 60)
    fee = 3 + extra_hours1 * 2
    if fee > 20:
        fee = 20

def print_ticket(minutes_parked,fee):
    print("{minutes_parked} min,RM{fee:.2f}")

entry_minutes1=time_to_minutes(8,50)
exit_minutes1= time_to_minutes (9,2)
minutes_parked=exit_minutes1 - entry_minutes1
fee1=calculate_parking_fee(minutes_parked1)

entry_minutes2=time_to_minutes(10,0)
exit_minutes2= time_to_minutes (12,30)
minutes_parked=exit_minutes2 - entry_minutes2
fee1=calculate_parking_fee(minutes_parked2)

entry_minutes3=time_to_minutes(9,15)
exit_minutes3= time_to_minutes (10,12)
minutes_parked=exit_minutes1 - entry_minutes3
fee1=calculate_parking_fee(minutes_parked3)
