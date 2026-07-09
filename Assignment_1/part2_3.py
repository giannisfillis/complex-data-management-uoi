# Giannis Fillis AM:5380

def pipelined_merge_join(r,s,t):
    result = []
    
    i,j,k = 0,0,0
    
    # outer loop, compute first the join(r,s)
    while i<len(r) and j<len(s):
        value_r = r[i][0]
        value_s = s[j][0]
        
        if value_r < value_s:
            i += 1
        elif value_r > value_s:
            j += 1
        else:
            # we have a match in r and s 
            match_key = value_r
            
            # get all tuples of r with the specific key
            r_group = []
            while i< len(r) and r[i][0] == match_key:
                r_group.append(r[i])
                i += 1
                
            # get all tuples of s with the specific key 
            s_group = []
            while j < len(s) and s[j][0] == match_key:
                s_group.append(s[j])
                j += 1
            
            # start of the pipelining,forwarding s_group,r_group to join with t 
            
            # push index k until you find the match_key 
            while k<len(t) and t[k][0] < match_key:
                k+= 1
                
            # if t has the match_key, find the matches
            t_group = []
            while k < len(t) and t[k][0] == match_key:
                t_group.append(t[k])
                k += 1
            
            #if all 3 joined (t_group != empty) create the final tuples
            if t_group:
                for r_tuple in r_group:
                    for s_tuple in s_group:
                        for t_tuple in t_group:
                            result.append((match_key, r_tuple[1], s_tuple[1], t_tuple[1]))
    
    return result
    
def three_way_sort_merge_join(r,s,t):
    
    i,j,k = 0,0,0
    result = []
    
    while i< len(r) and j < len(s) and k < len(t):
        key_r = r[i][0]
        key_s = s[j][0]
        key_t = t[k][0]
        
        # all three keys the same, we have a match
        if key_r == key_s == key_t:
            match_key = key_r 
            
            # gather all matching keys from r,s,t 
            
            r_matches = []
            while i< len(r) and r[i][0] == match_key:
                r_matches.append(r[i])
                i += 1
                
            s_matches = []
            while j<len(s) and s[j][0] == match_key:
                s_matches.append(s[j])
                j += 1
                
            t_matches = []
            while k < len(t) and t[k][0] == match_key:
                t_matches.append(t[k])
                k += 1
                
            # create the final tuples
            for r_tuple in r_matches:
                for s_tuple in s_matches:
                    for t_tuple in t_matches:
                        result.append((match_key, r_tuple[1], s_tuple[1], t_tuple[1]))
        else:
            
            #find the max of all 3 keys
            max_key = max(key_r, key_s, key_t)
            
            # move forward the left behind key
            if key_r < max_key: 
                i += 1
            if key_s < max_key: 
                j += 1
            if key_t < max_key: 
                k += 1
            
    return result
    
if __name__ == "__main__":
    r = [(1,'b1'), (2,'b2'), (3,'b3'), (4,'b4')]
    s = [(1,'c1'), (1,'c2'), (2,'c3'), (3,'c4')]
    t = [(1,'d1'), (2,'d2'), (3,'d3'), (5,'d4')]
    
    print("#### Pipelined Merge Join ####")
    result_pipeline = pipelined_merge_join(r,s,t)
    for res in result_pipeline:
        print(res)
        
    print("\n#### Three Way Merge Join ####")
    result_threeway = three_way_sort_merge_join(r,s,t)
    for res in result_threeway:
        print(res)
            
 