# Giannis Fillis AM:5380
import math
from meros1 import euclidean_distance, load_data, select_pivots

def compute_idistance(data, pivots, distances):
    
    n_objects = len(data)
    n_pivots = len(pivots)
    
    # arrays to store closest pivot and each distance 
    closest_pivots = [-1] * n_objects 
    closest_distances = [0.0] * n_objects
    
    # storing maxd(p) of each pivot 
    maxd_p = [0.0] * n_pivots 
    
    # finding npv(0) and maxd(p)
    for obj_id in range(n_objects):
        min_dist = float('inf')
        closest_p_idx = -1
        
        for p_idx in range(n_pivots):
            d = distances[obj_id][p_idx]
            if d < min_dist:
                min_dist = d
                closest_p_idx = p_idx 
                
        # storing the result
        closest_pivots[obj_id] = closest_p_idx
        closest_distances[obj_id] = min_dist 
        
        if min_dist > maxd_p[closest_p_idx]:
            maxd_p[closest_p_idx] = min_dist 
    
    #compute maxd 
    maxd = max(maxd_p)
    
    # compute idist
    idistance_array = []
    for obj_id in range(n_objects):
        p_idx = closest_pivots[obj_id]
        d = closest_distances[obj_id]
        
        # i*maxd + dist(o,pi)
        i_dist = (p_idx * maxd) + d 
        
        # add tuple (idist, oid)
        idistance_array.append((i_dist, obj_id))
    
    # sort by the first elem in the tuple 
    idistance_array.sort(key=lambda x: x[0])
    return idistance_array, maxd_p, maxd, closest_pivots
   
if __name__ == "__main__":
    filepath = "data10K10.txt"
    try:
        D = load_data(filepath)
        numpivots = 5
        
        pivots, distances = select_pivots(D, numpivots)

        idistance_array, maxd_p, maxd, closest_pivots = compute_idistance(D, pivots, distances)
        
        print("\n ---- Result of iDistance ----\n")
        print(f"maxd : {maxd:.4f}")
        print(f"maxd_p for every pivot: {[round(m, 4) for m in maxd_p]}")
    
    
    except FileNotFoundError:
        print("The file was not found")