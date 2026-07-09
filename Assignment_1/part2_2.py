# Giannis Fillis AM:5380

import sys
import csv
from part2_1 import sort_merge_semijoin

def load_airports(filename):
    airports = []
    with open(filename, 'r', encoding = 'utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                airports.append(tuple(row))
    return airports
    
def load_and_filter_routes(filename, target_aircraft):
    
    filtered_routes = []
    with open(filename, 'r', encoding= 'utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if row and len(row) >8 :
                plane_codes = row[8] # airplane type
                
                plane_list = plane_codes.split()

                if target_aircraft in plane_list:
                    temp = row[5]
                    row[5] = row[0]
                    row[0] = temp
                    filtered_routes.append(row)
                    
    return filtered_routes
    
def main():
    
    if len(sys.argv) <2:
        print("Usage : python3 part2_2.py <aircraft_type>")
        exit(1)
        
    target_aircraft = sys.argv[1]
    
    airports = load_airports("airports.dat")
    filtered_routes = load_and_filter_routes("routes.dat",target_aircraft)
    
    result_airports = sort_merge_semijoin(airports, filtered_routes)
        

    print(f"Number of airports accepting aircrafts of type '{target_aircraft}' : {len(result_airports)}")
    print(f"Airports accepting aircrafts of type '{target_aircraft}' :")
    for airport in result_airports:
        print(airport)
    
if __name__ == "__main__":
    main()
    
