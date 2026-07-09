# Giannis Fillis AM:5380

import csv

def hash_semijoin(r,s):
    
    # building the hash set
    s_keys = set()
    for tuple_s in s:
        s_keys.add(tuple_s[0])
        
    # checking each tuple of r
    result = []
    for tuple_r in r:
        if tuple_r[0] in s_keys:
            result.append(tuple_r)
            
    return set(result)
    
def hash_antisemijoin(r,s):

    # building the hash set
    s_keys = set()
    for tuple_s in s:
        s_keys.add(tuple_s[0])
        
    result = []
    for tuple_r in r:
        if tuple_r[0] not in s_keys:
            result.append(tuple_r)
            
    return set(result)
    
def sort_merge_semijoin(r,s):
    
    # sorting the two lists
    sorted_r = sorted(r, key= lambda x: int(x[0]))
    sorted_s = sorted(s, key= lambda x: int(x[0]))
    
    result = []
    i,j = 0,0
    
    while i < len(sorted_r) and j < len(sorted_s):
        value_r = int(sorted_r[i][0])
        value_s = int(sorted_s[j][0])
        
        if value_r < value_s :
            i += 1
        elif value_r > value_s:
            j += 1
        else:
            # found matching
            result.append(sorted_r[i])
            i += 1
    return result
    
def sort_merge_antisemijoin(r,s):
    
    # sorting the two lists
    sorted_r = sorted(r, key= lambda x: int(x[0]))
    sorted_s = sorted(s, key= lambda x: int(x[0]))
    
    result = []
    i,j = 0,0
    
    while i < len(sorted_r) and j < len(sorted_s):
        val_r = int(sorted_r[i][0])
        val_s = int(sorted_s[j][0])
        
        if val_r < val_s:
            # smaller key in r, for sure not in s 
            result.append(sorted_r[i])
            i += 1
        elif val_r > val_s:
            j+= 1
        else:
            # found a match
            i+= 1
    
    while i< len(sorted_r):
        result.append(sorted_r[i])
        i += 1
    return result

def load_airports(filename):
    airports = []
    with open(filename, 'r', encoding = 'utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                airports.append(tuple(row))
    return airports
    
def load_routes(filename):
    routes= []
    with open(filename, 'r', encoding = 'utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if row and len(row) > 5:
                temp = row[5]
                row[5] = row[0]
                row[0] = temp
                routes.append(row)
    return routes
    
    
    
def main():
    r = [(1,2), (1,4), (2,5)]
    s = [(1,'a'), (1, 'c'), (3, 'a')]
    
    print("### Hashing ###")
    print("Semijoin result:", hash_semijoin(r,s))
    print("Anti-semijoin result:", hash_antisemijoin(r,s))
    
    print("\n### Sort Merge ###")
    print("Semijoin result:", sort_merge_semijoin(r,s))
    print("Anti-semijoin result:", sort_merge_antisemijoin(r,s))
    
    airports_data = load_airports("airports.dat")
    routes_data = load_routes("routes.dat")
    
    print("\nTotal Airports: ", len(airports_data))
    print("Total Routes: ", len(routes_data))
    
    print("\n### Hashing ###")
    print("Semijoin result:", len(hash_semijoin(airports_data,routes_data)))
    print("Anti-semijoin result:", len(hash_antisemijoin(airports_data,routes_data)))
    
    print("\n### Sort Merge ###")
    print("Semijoin result:", len(sort_merge_semijoin(airports_data,routes_data)))
    print("Anti-semijoin result:", len(sort_merge_antisemijoin(airports_data,routes_data)))

if __name__ == "__main__":    
    main()
            
