# Giannis Fillis AM:5380
import time
from meros1 import load_data, select_pivots
from meros2 import compute_idistance
from meros3 import range_query_naive, range_query_pivot, range_query_idistance
from meros4 import knn_naive, knn_pivot, knn_idistance

def run_experiments():
    data_filepath = 'data10K10.txt'
    queries_filepath = 'queries10.txt'
    numpivots = 10
    
    # loading data and preparing
    print("Loading data and computing pivots")
    try:
        D = load_data(data_filepath)
        Q = load_data(queries_filepath)
    except:
        print("Error: No file found")
        return 
    
    num_queries = len(Q)
    
    pivots, distances = select_pivots(D, numpivots)
    idistance_array, maxd_p, maxd, closest_pivots = compute_idistance(D, pivots, distances)
    
    epsilons = [0.1, 0.2, 0.4, 0.8]
    range_results = []
    
    print("Starting Range Query Experiments")
    
    for eps in epsilons:
        print(f"Executing for e = {eps}\n")
        
        t_naive, t_pivot, t_idist = 0.0, 0.0, 0.0
        comp_naive, comp_pivot, comp_idist = 0, 0.0, 0.0
        
        for q in Q:
            # naive
            start = time.time()
            _, comp = range_query_naive(D, q, eps)
            t_naive += (time.time() - start)
            comp_naive += comp 
            
            # pivot 
            start = time.time()
            _, comp = range_query_pivot(D, q, eps, pivots, distances)
            t_pivot += (time.time() - start)
            comp_pivot += comp 
            
            # idistance 
            start = time.time()
            _, comp = range_query_idistance(D, q, eps, pivots, idistance_array, maxd, maxd_p, closest_pivots)
            t_idist += (time.time() - start)
            comp_idist += comp 
        
        range_results.append([eps, t_naive, t_pivot, t_idist,
                             int(comp_naive / num_queries), comp_pivot / num_queries, comp_idist / num_queries])
    with open('result_range.txt', 'w', encoding = 'utf-8') as f:
        # headlines
        f.write("epsilon time_naive time_pivot time_idist comps_naive comps_pivot comps_idist\n")
        # writing data 
        for row in range_results:
            line_str = " ".join(str(val) for val in row)
            f.write(line_str + "\n")
    print("Finished with Range Queries")
        
    # second experiment
    k_values = [1, 5, 10, 50, 100]
    knn_result = []
    print("\nStarting Experiments of kNN Queries")
    for k in k_values:
        print(f"Executing for k = {k}")
        tn, tp, ti = 0.0, 0.0, 0.0
        comp_n, comp_p, comp_i = 0, 0.0, 0.0
            
        for q in Q:
            # naive
            start = time.time()
            _, comp = knn_naive(D, q, k)
            tn += (time.time() - start)
            comp_n += comp 
            
            # pivot 
            start = time.time()
            _, comp = knn_pivot(D, q, k, pivots, distances)
            tp += (time.time() - start)
            comp_p += comp 
            
            # idistance 
            start = time.time()
            _, comp = knn_idistance(D, q, k, pivots, idistance_array, maxd, maxd_p, closest_pivots)
            ti += (time.time() - start)
            comp_i += comp 
        knn_result.append([k, tn, tp, ti,
                             int(comp_n / num_queries), comp_p / num_queries, comp_i / num_queries])
    with open('result_knn.txt', 'w', encoding = 'utf-8') as f:
        # headlines
        f.write("k time_naive time_pivot time_idist comps_naive comps_pivot comps_idist\n")
        # writing data 
        for row in knn_result:
            line_str = " ".join(str(val) for val in row)
            f.write(line_str + "\n")
    print("Finished with knn Queries")

if __name__ == "__main__":
    run_experiments()