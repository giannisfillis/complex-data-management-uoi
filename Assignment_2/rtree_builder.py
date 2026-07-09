# Giannis Fillis AM: 5380

import sys
import math

class Record:
    # either a leaf or an mbr to a node
    def __init__(self, id, geo, is_leaf):
        self.id = id
        self.geo = geo # (x,y) or [x_low, y_low,,x_high,y_high]
        self.is_leaf = is_leaf 
        
    @property
    def x_center(self):
        if self.is_leaf:
            return self.geo[0]
        return (self.geo[0] + self.geo[2])/2

    @property
    def y_center(self):
        if self.is_leaf:
            return self.geo[1]
        return (self.geo[1] + self.geo[3])/2
    

class Node:
    # node of the r-tree
    def __init__(self, node_id, level, is_leaf, records):
        self.node_id = node_id
        self.level = level
        self.is_leaf = is_leaf
        self.records = records
        
    def get_mbr(self):
        if self.is_leaf:
            min_x = min(e.geo[0] for e in self.records)
            max_x = max(e.geo[0] for e in self.records)
            min_y = min(e.geo[1] for e in self.records)
            max_y = max(e.geo[1] for e in self.records)
        else:
            min_x = min(e.geo[0] for e in self.records)
            max_x = max(e.geo[2] for e in self.records)
            min_y = min(e.geo[1] for e in self.records)
            max_y = max(e.geo[3] for e in self.records)
        return [min_x, min_y, max_x, max_y]
        
    def get_area(self):
        if self.is_leaf:
            return 0.0
        x_low, y_low, x_high, y_high = self.get_mbr()
        return (x_high - x_low) * (y_high - y_low)
        
    def create_string(self):
        
        if self.is_leaf:
            flag = 0
        else:
            flag = 1
        parts = [f"{self.node_id}",f"{len(self.records)}",f"{flag}"]
        records_str = []
        for e in self.records:
            if self.is_leaf:
                # (record_id, (x,y))
                records_str.append(f"({e.id},({e.geo[0]}, {e.geo[1]}))")
            else:
                # (node_id, [x_low, y_low, x_high, y_high])
                records_str.append(f"({e.id},[{e.geo[0]}, {e.geo[1]}, {e.geo[2]}, {e.geo[3]}])")
        return " , ".join(parts) + " , " + " , ".join(records_str)
        
# only for one level of the tree 
def build_level(records, max_cap, min_cap, is_leaf, level, tree_nodes):
    N = len(records)
    
    if N <= max_cap:
        node_id = len(tree_nodes)
        node = Node(node_id, level, is_leaf, records)
        tree_nodes.append(node)
        return [node]
    
    # applying str only on the leafs
    if is_leaf:
        P = math.ceil(N / max_cap) # number of pages
        S = math.ceil(math.sqrt(P)) # number of vertical slices 
        
        records.sort(key=lambda e: e.x_center)
        
        # creating the slices 
        slice_len = S * max_cap
        slices = [records[i : i + slice_len] for i in range(0, N, slice_len)]
        
        all_sorted_records = []
        for sl in slices:
            sl.sort(key=lambda e: e.y_center)
            all_sorted_records.extend(sl)
    else:
        all_sorted_records = records
        
    level_nodes = []
    chunks = []
    
    # split records into groups of size max_cap
    for i in range(0, N, max_cap):
        chunks.append(all_sorted_records[i : i + max_cap])
        
    
    if len(chunks) > 1 and len(chunks[-1]) < min_cap:
        needed = min_cap - len(chunks[-1]) 
        borrowed = chunks[-2][-needed:]
        chunks[-2] = chunks[-2][:-needed]
        chunks[-1] = borrowed + chunks[-1]
          
    for chunk in chunks:
        node_id = len(tree_nodes)
        node = Node(node_id, level, is_leaf, chunk)
        tree_nodes.append(node)
        level_nodes.append(node)
            
    return level_nodes 
        
def main():
    if len(sys.argv) != 3:
        print("Usage: python3 rtree_builder.py <input_file> <output_file>")
        sys.exit(1)
        
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    #print(input_file)
    #print(output_file)
    
    # parameters
    MAX_LEAF = 51
    MIN_LEAF = 20
    MAX_INT = 28
    MIN_INT = 11
    
    records = []
    
    # read data
    with open(input_file, 'r') as f:
        lines = f.readlines()
        # first line is just the count of elems
        for i, line in enumerate(lines[1:]):
            parts = line.strip().split()
            if len(parts) >= 2:
                x, y = float(parts[0]), float(parts[1])
                records.append(Record(i+1, (x,y), is_leaf= True)) # id starting from 1
    
    tree_nodes = []
    current_level_records = records
    is_leaf_level = True 
    level = 0
    
    # tree construction
    while True:
        
        max_cap = MAX_LEAF if is_leaf_level else MAX_INT 
        min_cap = MIN_LEAF if is_leaf_level else MIN_INT
        
        level_nodes = build_level(current_level_records, max_cap, min_cap, is_leaf_level, level, tree_nodes)
        
        if len(level_nodes) == 1:
            break # reached the root
            
        # prepare mbrs for next level
        current_level_records = []
        for node in level_nodes:
            current_level_records.append(Record(node.node_id, node.get_mbr(), is_leaf=False))
        
        is_leaf_level = False
        level += 1
        
    #compute and print stats
    levels_dict = {}
    for node in tree_nodes:
        if node.level not in levels_dict:
            levels_dict[node.level] = []
        levels_dict[node.level].append(node)
        
    for level in sorted(levels_dict.keys()):
        nodes_in_level = levels_dict[level]
        avg_area = sum(n.get_area() for n in nodes_in_level) / len(nodes_in_level)
        print(f"{len(nodes_in_level)} nodes at level {level} with average MBR area {avg_area}")
        
    # write to file
    with open(output_file, 'w') as f:
        for node in tree_nodes:
            f.write(node.create_string() + "\n")
    
 #Beijing_restaurants.txt rtree.csv   
if __name__ == "__main__":
    main()
    
        
        
