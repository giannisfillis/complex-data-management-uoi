# Giannis Fillis AM:5380
import math

def euclidean_distance(v1, v2):
    return math.sqrt(sum((a - b)**2 for a,b in zip(v1,v2)))
    
def load_data(filepath):
    data = []
    with open(filepath, 'r') as f:
        for line in f:
            clean_line = line.replace(',', ' ').strip() # in case there is a file with commas
            if clean_line:
                vector = [float(x) for x in clean_line.split()]
                data.append(vector)
    return data 
    
def select_pivots(data, numpivots):
    
    n_objects = len(data)
    pivots = []
    
    # initialize array, the size is (num of objects) * (num of pivots)
    distances = [[0.0] * numpivots for _ in range(n_objects)]
    
    if numpivots == 0:
        return pivots, distances 
    
    # define seed
    seed_idx = 0
    
    # find first pivot 
    max_dist = -1.0
    p0_idx = -1
    for i in range(n_objects):
        d = math.dist(data[seed_idx], data[i])
        if d > max_dist:
            max_dist = d
            p0_idx = i
    pivots.append(p0_idx)
    
    # compute distances of all objects from first pivot
    for i in range(n_objects):
        distances[i][0] = math.dist(data[i], data[p0_idx])
        
    if numpivots == 1:
        return pivots, distances 
        
    # find second pivot 
    max_dist = -1.0
    p1_idx = -1
    for i in range(n_objects):
        #using the precomputed dist 
        d = distances[i][0]
        if d > max_dist:
            max_dist = d
            p1_idx = i 
    pivots.append(p1_idx)
    
    #computing distances of all objects from second pivot 
    for i in range(n_objects):
        distances[i][1] = math.dist(data[i], data[p1_idx])
        
    # find the other pivots
    for k in range(2, numpivots):
        max_sum_dist = -1.0
        pk_idx = -1
        
        for i in range(n_objects):
            # computing sum of distances 
            sum_dist = sum(distances[i][j] for j in range(k))
            
            if sum_dist > max_sum_dist:
                max_sum_dist = sum_dist 
                pk_idx = i
        pivots.append(pk_idx)
        
        for i in range(n_objects):
            distances[i][k] = math.dist(data[i], data[pk_idx])
            
    return pivots, distances
    
if __name__ == "__main__":
    filepath = "data10K10.txt"
    try:
        D = load_data(filepath)
        numpivots = 5
        
        pivots, distances = select_pivots(D, numpivots)
        print(f"pivots: {pivots}")
    
    except FileNotFoundError:
        print("The file was not found")
    