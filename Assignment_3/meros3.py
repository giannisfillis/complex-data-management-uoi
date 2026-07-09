# Giannis Fillis AM:5380
from meros1 import euclidean_distance, load_data, select_pivots
from meros2 import compute_idistance
import time
import sys
import math
# helping function for binary search 
def binary_search_lower_bound(arr, target_value):

    low, high = 0, len(arr) -1
    ans = len(arr) # if nothing is found, return this 
    
    while low <= high:
        mid = (low + high) // 2
        if arr[mid][0] >= target_value:
            ans = mid 
            high = mid - 1
        else:
            low = mid + 1
    return ans 
  
# naive method
def range_query_naive(data, q, epsilon):
    result = []
    dist_comps = 0
    
    for obj_id, o in enumerate(data):
        dist_comps += 1
        d = euclidean_distance(q, o)
        if d <= epsilon:
            result.append(obj_id)
    return result, dist_comps
    
# pivot based method 
def range_query_pivot(data, q, epsilon, pivots, distances):
    result = []
    dist_comps = 0
    n_pivots = len(pivots)
    
    # compute distance of q from all pivots, just one time
    q_to_pivots = []
    for p_idx in pivots:
        dist_comps += 1
        q_to_pivots.append(math.dist(q, data[p_idx]))
        
    # check for every object 
    for obj_id, o in enumerate(data):
        pruned = False
        
        # check triangle inequality for every pivot 
        for i in range(n_pivots):
            dist_p_o = distances[obj_id][i]
            dist_p_q = q_to_pivots[i]
        
            if (abs(dist_p_o - dist_p_q) > epsilon ):
                pruned = True 
                break # it is pruned, we dont check the others
        
        # if no pivot pruned it, we calculate the exact distance 
        if not pruned:
            dist_comps += 1
            if (euclidean_distance(q, o) <= epsilon):
                result.append(obj_id)
    return result, dist_comps 
    
# idistance method
def range_query_idistance(data, q, epsilon, pivots, idistance_array, maxd, maxd_p, closest_pivots):
    
    result = []
    dist_comps = 0
    for i, p_idx in enumerate(pivots):
        # calculate distance of q from current pivot i 
        dist_comps += 1
        dist_p_q = euclidean_distance(q, data[p_idx])

        if dist_p_q - epsilon > maxd_p[i]:
            continue 
        
        # set search bounds for this pivot 
        # [maxd*i + dist(p,q) - e, maxd*i + dist(p,q) + e]
        base_val = i*maxd 
        lower_bound = max(base_val, base_val + dist_p_q - epsilon)
        upper_bound = base_val +  dist_p_q + epsilon

        # searching for the start 
        idx = binary_search_lower_bound(idistance_array, lower_bound)
        
        starting_idx = idx 
        # linear scan from start 
        while idx < len(idistance_array):
            i_dist, obj_id = idistance_array[idx]

            # if we go out of bounds, break 
            if i_dist > upper_bound:
                break 
            
            # if we go out of the partition, break
            if i_dist > (base_val + maxd_p[i]):
                break 

            if closest_pivots[obj_id] == i:
                dist_comps += 1
                d = euclidean_distance(q, data[obj_id])
                if d <= epsilon:
                    result.append(obj_id)
            idx += 1
            
    return result, dist_comps

if __name__ == "__main__":
    # file names
    data_filepath = 'data10K10.txt'
    queries_filepath = 'queries10.txt'
    
    try:
        # reading input 
        if len(sys.argv) == 3:
            numpivots = int(sys.argv[1])
            epsilon = float(sys.argv[2])
        else:
            print("Usage: python3 meros3.py <numpivots> <epsilon>")
            sys.exit()

        # loading data and queries
        D = load_data(data_filepath)
        Q = load_data(queries_filepath)
        num_queries = len(Q)
        
        if num_queries == 0:
            print("Error with the Query file")
            sys.exit(1)

        # preparing, running meros1,meros2 
        pivots, distances = select_pivots(D, numpivots)
        idistance_array, maxd_p, maxd, closest_pivots = compute_idistance(D, pivots, distances)
        
        # initialize counters
        total_time_naive = 0.0
        total_time_pivot = 0.0
        total_time_idistance = 0.0

        total_dist_comps_naive = 0
        total_dist_comps_pivot = 0
        total_dist_comps_idistance = 0

        # execute queries 
        for q in Q:
            # naive 
            start_time = time.time()
            res_naive, comps_naive = range_query_naive(D, q, epsilon)
            total_time_naive += (time.time() - start_time)
            total_dist_comps_naive += comps_naive

            # pivot based 
            start_time = time.time()
            res_pivot, comps_pivot = range_query_pivot(D, q, epsilon, pivots, distances)
            total_time_pivot += (time.time() - start_time)
            total_dist_comps_pivot += comps_pivot

            # iDistance 
            start_time = time.time()
            res_idist, comps_idist = range_query_idistance(D, q, epsilon, pivots, idistance_array, maxd, maxd_p, closest_pivots)
            total_time_idistance += (time.time() - start_time)
            total_dist_comps_idistance += comps_idist

        # Compute avgs
        avg_dist_naive = total_dist_comps_naive / num_queries
        avg_dist_pivot = total_dist_comps_pivot / num_queries
        avg_dist_idist = total_dist_comps_idistance / num_queries

        # print the results
        print(f"average distance comp per query (Naive) = {int(avg_dist_naive)}")
        print(f"average distance comp per query (Pivot-based) = {avg_dist_pivot}")
        print(f"average distance comp per query (iDistance) = {avg_dist_idist}")
        print(f"total time Naive = {total_time_naive}")
        print(f"total time Pivot-based = {total_time_pivot}")
        print(f"total time iDistance = {total_time_idistance}")

    except FileNotFoundError as e:
        print(f"Error, cant open file")
    except ValueError:
        print("Error, give valid numbers for numpivots and epsilon.")
