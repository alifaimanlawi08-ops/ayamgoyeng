# Lab 03 Exercise 3: Cinema Seat Finder
seats = (1,0,0,1,0,1,0,0)
def has_adjacent_seats (seats):
    for i in range (len(seats)-1):
        if seats[i] == 0 and seats[i+1] == 0:
            return True
        else:
            return False
        

print(has_adjacent_seats(seats))
