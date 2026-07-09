# Giannis Fillis AM:5380

import sys

def parse_ew_hist(filename):
    bins = []
    with open(filename, 'r', encoding= 'utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            # reading [10,20] : 100
            parts = line.split(":")
            range_part = parts[0].strip()[1:-1] # remove brackets
            count_part = int(parts[1].strip())
            
            start_value, end_value = range_part.split(",")
            bin_start = int(start_value.strip())
            bin_end = int(end_value.strip())
            
            bins.append((bin_start, bin_end, count_part))
    return bins 
    
def parse_ed_hist(filename):
    bins = []
    with open(filename, 'r', encoding = 'utf-8') as f:
        lines = f.readlines()
        
        # clean lines
        bounds = lines[0].replace("Boundaries:", "").strip()
        counts = lines[1].replace("Counts Per Bin:", "").strip()
        
        # turn into lists 
        boundaries = list(map(int, bounds.split(",")))
        # remove [ ] before split
        counts = list(map(int, counts[1:-1].split(",")))
        
        for i in range(len(counts)):
            bins.append((boundaries[i], boundaries[i+1], counts[i]))
            
    return bins 
            
def estimate_count(bins, a, b):
    
    estimate = 0
    for bin_start, bin_end, count in bins:
        
        # finding the upper,lower limit of the intersection 
        overlap_start = max(a, bin_start)
        overlap_end = min(b, bin_end)
        
        # check if the overlap exists
        if overlap_start <= overlap_end:
        
            bin_width = bin_end - bin_start
            
            if bin_width > 0:
                fraction = (overlap_end - overlap_start)/ bin_width
                estimate += float(fraction * count)
            else:
                # if the bin is just a point px [26,26]
                if a<= bin_start <= b:
                    estimate += count
    return estimate 
        
        
def calculate_actual_count(data_file, a, b):
    
    count=0
    with open(data_file, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if (len(parts)>=2):
                age = int(parts[1])
                if a<=age<=b:
                    count += 1
    return count
        
            
def main():
    
    if(len(sys.argv) !=3):
        print("Usage in the terminal : python3 estimate_hist.py <a> <b>")
        sys.exit(1)
    
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    
    
    try:
        ew_bins = parse_ew_hist("equi_width_hist.txt")
        ed_bins = parse_ed_hist("equi_depth_hist.txt")
    except FileNotFoundError:
        print("Error: The file wasnt found")
        sys.exit(1)
    
    estimation_ew = estimate_count(ew_bins, a, b)
    estimation_ed = estimate_count(ed_bins, a, b)
    
    actual_count = calculate_actual_count("final_general.dat", a, b)
    
    print(f"Query range [{a},{b}]")
    print(f"Estimated result (Equi_width) : {estimation_ew}")
    print(f"Estimated result (Equi_depth) : {estimation_ed}")
    print(f"Actual result : {int(actual_count)}")
    
if __name__ == "__main__": 
    main()
