# Lab 03 Exercise 2: Subway Station Hop Counter
stations = ("Central", "Marina", "Bukit", "Orchard", "Sentosa")

def find_station(stations,station_name):
    for i in range (len (stations)):
        if stations[i]==station_name:
            return i
    return -1  

def count_stops(stations,start,end):
    start_index = find_station(stations,start)
    end_index = find_station(stations,end)
    
    if start_index == -1 or end_index == -1:
        return -1

    return abs(end_index - start_index)

tations = ("Central", "Marina", "Bukit", "Orchard", "Sentosa")
print (count_stops(stations, "Marina","Sentosa"))
print (count_stops(stations, "Marina","unknown"))