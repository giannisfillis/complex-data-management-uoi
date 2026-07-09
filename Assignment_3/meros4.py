# Giannis Fillis AM:5380
from meros1 import euclidean_distance, load_data, select_pivots
from meros2 import compute_idistance
from meros3 import binary_search_lower_bound
import time
import sys
import heapq
import math


# naive version
def knn_naive(data, q, k):
    heap = []
    dist_comps = 0
    
    for obj_id, o in enumerate(data):
        dist_comps += 1
        d = euclidean_distance(q,o)
        
        if len(heap) < k:
            # storing (-d,obj_id) to work as max_heap
            heapq.heappush(heap, (-d, obj_id))
        else:
            # the first one is the max distance
            if d < -heap[0][0]:
                heapq.heapreplace(heap, (-d, obj_id))
    
    # turn them into positive distances, sorted so that the first is the closest
    result = [(obj_id, -d) for d, obj_id in sorted(heap, key = lambda x: -x[0])]
    return result, dist_comps
    
# pivot based version
def knn_pivot(data, q, k, pivots, distances):
    heap = []
    dist_comps = 0
    n_pivots = len(pivots)
    
    # calculate distances of q from each pivot (just one time)
    q_to_pivots = []
    for p_idx in pivots:
        dist_comps += 1
        q_to_pivots.append(math.dist(q, data[p_idx]))
        
    # scan objects
    for obj_id, o in enumerate(data):
        if len(heap) < k:
            # heap isnt full yet
            dist_comps += 1
            d = euclidean_distance(q, o)
            heapq.heappush(heap, (-d, obj_id))
        else:
            # heap has k elems, so we have a bound e
            epsilon = -heap[0][0]
            pruned = False 
            
            # check triangle inequality
            for i in range(n_pivots):
                dist_p_o = distances[obj_id][i]
                dist_p_q = q_to_pivots[i]
                
                if abs(dist_p_o - dist_p_q) > epsilon:
                    pruned = True
                    break
            if not pruned:
                dist_comps += 1
                d = euclidean_distance(q, o)
                if d <= epsilon:
                    heapq.heapreplace(heap, (-d, obj_id))
    
    result = [(obj_id, -d) for d, obj_id in sorted(heap, key = lambda x: -x[0])]
    return result, dist_comps

    
def knn_idistance(data, q, k, pivots, idistance_array, maxd, maxd_p, closest_pivots):
    heap = []
    dist_comps = 0
    n_pivots = len(pivots)
    

    # find closest pivot 
    q_to_pivots = []
    closest_p_idx = -1
    min_p_dist = float('inf')
    
    for i, p_idx in enumerate(pivots):
        dist_comps += 1
        d = euclidean_distance(q, data[p_idx])
        q_to_pivots.append(d)
        if d < min_p_dist:
            min_p_dist = d
            closest_p_idx = i
            
    # closest pivot 
    base_val_closest = closest_p_idx * maxd
    idx = binary_search_lower_bound(idistance_array, base_val_closest)
    
    while idx < len(idistance_array):
        i_dist, obj_id = idistance_array[idx]
        
        # stop if out of the partition 
        if i_dist > (base_val_closest + maxd_p[closest_p_idx]):
            break
        
        if closest_pivots[obj_id] == closest_p_idx:        
            dist_comps += 1
            d = euclidean_distance(q, data[obj_id]) 
            if len(heap) < k:
                heapq.heappush(heap, (-d, obj_id))
            else:
                if d < -heap[0][0]: 
                    heapq.heapreplace(heap, (-d, obj_id))
        idx += 1

    # other pivots
    for i in range(n_pivots):
        if i == closest_p_idx:
            
            continue
            
        base_val = i * maxd
        dist_p_q = q_to_pivots[i]
        
        # heap is full, get the current epsilon
        if len(heap) == k:
            epsilon = -heap[0][0]
        else:
            epsilon = float('inf')
        
        # prune the whole partition
        if (epsilon != float('inf')) and (dist_p_q - epsilon > maxd_p[i]):
            continue
            
        if epsilon != float('inf'):
            lower_bound = max(base_val, base_val + dist_p_q - epsilon)
            upper_bound = base_val +  dist_p_q + epsilon
        else:
            lower_bound = base_val 
            upper_bound = float('inf')
        
        idx = binary_search_lower_bound(idistance_array, lower_bound)
        
        while idx < len(idistance_array):
            i_dist, obj_id = idistance_array[idx]
            
            if i_dist > upper_bound:
               break

            # stop if we go out of the partition 
            if i_dist > (base_val + maxd_p[i]):
               break
               
            if closest_pivots[obj_id] == i:
                dist_comps += 1
                d = euclidean_distance(q, data[obj_id])
                if len(heap) < k:
                    heapq.heappush(heap, (-d, obj_id))                   
                elif d < -heap[0][0]:
                    heapq.heapreplace(heap, (-d, obj_id))

                    
            idx += 1
            
    # sort 
    result = [(obj_id, -d) for d, obj_id in sorted(heap, key=lambda x: -x[0])]
    return result, dist_comps


if __name__ == "__main__":
    # file names
    data_filepath = 'data10K10.txt'
    queries_filepath = 'queries10.txt'
    
    try:
        # get input
        if len(sys.argv) == 3:
            numpivots = int(sys.argv[1])
            k = int(sys.argv[2])
        else:
            print("Usage: python3 meros4.py <numpivots> <k>")
            sys.exit()
            

        # load data and queries
        D = load_data(data_filepath)
        Q = load_data(queries_filepath)
        num_queries = len(Q)
        
        if num_queries == 0:
            print("Error with the Query file")
            sys.exit(1)

        # executing meros1, meros2 
        pivots, distances = select_pivots(D, numpivots)
        idistance_array, maxd_p, maxd, closest_pivots = compute_idistance(D, pivots, distances)

        total_time_naive_knn = 0.0
        total_time_pivot_knn = 0.0
        total_time_idist_knn = 0.0
        total_comps_pivot_knn = 0
        total_comps_idist_knn = 0

        for q in Q:
            # naive knn
            start_time = time.time()
            res_naive, _ = knn_naive(D, q, k)
            total_time_naive_knn += (time.time() - start_time)

            # pivot knn
            start_time = time.time()
            dist_comps = 0
            res_pivot, comps_pivot = knn_pivot(D, q, k, pivots, distances)
            total_time_pivot_knn += (time.time() - start_time)
            total_comps_pivot_knn += comps_pivot

            # iDistance knn
            start_time = time.time()
            dist_comps = 0  
            res_idist, comps_idist = knn_idistance(D, q, k, pivots, idistance_array, maxd, maxd_p, closest_pivots)
            dist_comps_idistance = dist_comps              
            total_time_idist_knn += (time.time() - start_time)
            total_comps_idist_knn += comps_idist

        print(f"average distance comp per query (Pivot-based kNN) = {total_comps_pivot_knn / num_queries}")
        print(f"average distance comp per query (iDistance kNN) = {total_comps_idist_knn / num_queries}")
        print(f"total time Naive kNN = {total_time_naive_knn}")
        print(f"total time Pivot-based kNN = {total_time_pivot_knn}")
        print(f"total time iDistance kNN = {total_time_idist_knn}")
    except FileNotFoundError as e:
        print("Error, cant open file")
    except ValueError:
        print("Error, give valid numbers for numpivots and k.")
        
