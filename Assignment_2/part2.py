# Giannis Fillis AM: 5380

import sys
import math
import ast
import heapq

nodes = {}

def mbr_overlaps_window(mbr, w):
    #checking if the mbr overlaps a window window
    return not (mbr[2] < w[0] or mbr[0] > w[2] or mbr[3] < w[1] or mbr[1] > w[3])
    
def point_inside_window(pt, w):
    # check if a point is inside a window 
    return w[0] <= pt[0] <= w[2] and w[1] <= pt[1] <= w[3]
    
def point_distance(p1, p2):
    # euclidean distance between two points
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)
    
def min_dist_mbr_point(mbr, p):
    # min distance of an mbr from a point 
    distance_x = max(0,mbr[0]-p[0],p[0] - mbr[2])
    distance_y = max(0, mbr[1] - p[1], p[1] - mbr[3])
    return math.sqrt(distance_x*distance_x + distance_y*distance_y)
    
def window_range_query(root_id, window):
    # window rtree.csv windowRangeQueries.txt
    results = []
    stack = [root_id]
    
    while stack:
        node_id = stack.pop()
        node = nodes[node_id]
        
        if node['is_leaf']: 
            for ptr, geo in node['records']:
                if point_inside_window(geo, window):
                    results.append(ptr)
        else:
            for ptr, geo in reversed(node['records']):
                if mbr_overlaps_window(geo, window):
                    stack.append(ptr)
    return results 
    
def distance_range_query(root_id, q, epsilon):
    #distance rtree.csv distanceRangeQueries.txt
    results = []
    stack = [root_id]
    
    while stack:
        node_id = stack.pop()
        node = nodes[node_id]
        
        if node['is_leaf']:
            for ptr, geo in node['records']:
                dist = point_distance(geo, q)
                if dist <= epsilon:
                    results.append(ptr)
        else:
            for ptr, geo in reversed(node['records']):
                min_dist = min_dist_mbr_point(geo, q)
                if min_dist <= epsilon:
                    stack.append(ptr)
    return results 
    
    
def knn_query(root_id, q, k):
    #knn rtree.csv NNQueries.txt 10
    results = []
    pq = []
    tie_breaker = 0
    
    #initialize with root
    root = nodes[root_id]
    for ptr, geo in root['records']:
        if root['is_leaf']:
            dist = point_distance(geo, q)
            heapq.heappush(pq, (dist, tie_breaker, True, ptr, geo))
        else:
            min_d = min_dist_mbr_point(geo,q)
            heapq.heappush(pq, (min_d, tie_breaker, False, ptr, geo))
        tie_breaker += 1
        
    while pq and len(results) < k:
        dist, _ , is_point, ptr, geo = heapq.heappop(pq)
        if is_point:
            results.append(ptr)
        else:
            # its an mbr, reading the node and putting the kids to the heap
            child_node = nodes[ptr]
            for c_ptr, c_geo in child_node['records']:
                if child_node['is_leaf']:
                    c_dist = point_distance(c_geo, q)
                    heapq.heappush(pq, (c_dist, tie_breaker, True, c_ptr, c_geo))
                else:
                    c_min_d = min_dist_mbr_point(c_geo, q)
                    heapq.heappush(pq, (c_min_d, tie_breaker, False, c_ptr, c_geo))
                tie_breaker += 1
    return results 
    
    
def load_tree(csv_file):
    nodes = {}
    root_id = -1
    with open(csv_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split(' , ')
            node_id = int(parts[0])
            num_records = int(parts[1])
            is_leaf = (int(parts[2]) == 0)
            
            records = []
            for rec_str in parts[3:]:
                record = ast.literal_eval(rec_str)
                records.append(record)
                
            nodes[node_id] = {
                'is_leaf': is_leaf,
                'records': records
            }
            root_id = node_id # last to be read is the root 
    return nodes, root_id 

def parse_query_line(line):
    clean_line = line.replace('[','').replace(']','').strip()
    return [float(x) for x in clean_line.split()]
    
def main():
    global nodes
    
    if len(sys.argv) < 4:
        print("Usage: python3 part2.py <query_type> <rtree.csv> <queries.txt> [k]")
        print("query_type: window, distance, knn")
        sys.exit(1)
        
    query_type = sys.argv[1].lower()
    tree_file = sys.argv[2]
    query_file = sys.argv[3]
    
    # load tree
    nodes, root_id = load_tree(tree_file)
    
    # execute query
    with open(query_file,'r') as f:
        lines = f.readlines()
        
    for idx, line in enumerate(lines):
        if not line.strip(): continue 
        
        q_params = parse_query_line(line)
        
        if query_type == "window":
            # q_params = [x_low, y_low, x_high, y_high]
            res = window_range_query(root_id, q_params)
            res_str = ",".join(map(str, res))
            print(f"{idx} ({len(res)}): {res_str}")
            
        elif query_type == "distance":
            # q_params = [x, y, epsilon]
            q = (q_params[0], q_params[1])
            epsilon = q_params[2]
            res = distance_range_query( root_id, q, epsilon)
            res_str = ",".join(map(str, res))
            print(f"{idx} ({len(res)}): {res_str}")
            
        elif query_type == "knn":
            # q_params = [x, y]
            if len(sys.argv) != 5:
                print("Error you have to give a parameter k")
                sys.exit(1)
            k = int(sys.argv[4])
            q = (q_params[0], q_params[1])
            res = knn_query(root_id, q, k)
            res_str = ",".join(map(str, res))
            print(f"{idx}: {res_str}")
            
if __name__ == "__main__":
    main()
