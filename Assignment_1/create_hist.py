# Giannis Fillis AM:5380
import matplotlib.pyplot as plt

def create_histogram(data_file, ew_file, ed_file, num_of_bins=10):
    ages = []
    
    with open(data_file, 'r') as f:
        for line in f:
            parts = line.strip().split()
            ages.append(int(parts[1]))
    
    ages.sort() #sorting the ages 
    total_elements = len(ages)
    
    # variables for the plot
    ew_labels = []
    ew_counts = []
    ed_labels = []
    ed_counts = []
    
    
    # equi-width histogram 
    with open(ew_file, 'w', encoding= 'utf-8') as out_ew:
        
        min_value = ages[0]
        max_value = ages[-1]
        width = (max_value - min_value)/num_of_bins
        
        equi_width_counts = [0]* num_of_bins # array to count the total elems in each bin 
        
        # adding each age to the bins
        for age in ages:
            bin_index = int((age- min_value)/width)
            if bin_index == num_of_bins: # if it is the max value, add it to the last bin
                bin_index -= 1
            equi_width_counts[bin_index] += 1
            
        # writing to the file 
        for i in range(num_of_bins):
            bin_min_value = int(min_value + i*width)
            bin_max_value = int(min_value + (i+1)*width)
            
            bracket = ")" if i<num_of_bins -1 else "]"
            
            if i==0:
                label = f"<={bin_max_value}"
            elif i == num_of_bins -1 :
                label = f">{bin_min_value}"
            else:
                label = f"{bin_min_value}-{bin_max_value}"
            
            out_ew.write(f"[{bin_min_value}, {bin_max_value}{bracket} : {equi_width_counts[i]}\n")
            # save the data for the plot
            ew_labels.append(label)
            ew_counts.append(equi_width_counts[i])
    
    # equi-depth histogram
    with open(ed_file, 'w', encoding = 'utf-8') as out_ed:
        elem_count = total_elements // num_of_bins
        remainder = total_elements % num_of_bins
        
        boundaries = [ages[0]]
        counts = []
        
        current_index = 0
        for i in range(num_of_bins):
            elems_for_current_bin = elem_count + (remainder if i==num_of_bins-1 else 0)
            counts.append(elems_for_current_bin)
            
            end_index = current_index + elems_for_current_bin - 1
            bin_end_value = int(ages[end_index])
            boundaries.append(bin_end_value)
            
            if i==0:
                label = f"<={bin_end_value}"
            elif i == num_of_bins -1 :
                label = f">{boundaries[i]}"
            else:
                label = f"{boundaries[i]}-{bin_end_value}"
                
            ed_labels.append(label)
            ed_counts.append(elems_for_current_bin)
            
            current_index += elems_for_current_bin
            
        
        # turning lists into strings 
        bounds = ",".join(map(str, boundaries))
        counts_str = "[" + ",".join(map(str, counts)) + "]"
        
        out_ed.write(f"Boundaries: {bounds}\n")
        out_ed.write(f"Counts Per Bin: {counts}\n")
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    ax1.bar(ew_labels, ew_counts, edgecolor='white', width=0.6)
    ax1.set_title('Equal width')
    ax1.grid(axis='y', linestyle='--', alpha=0.7)       
            
    ax2.bar(ed_labels, ed_counts, edgecolor='white', width=0.6) 
    ax2.set_title('Equal Depth')
    ax2.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig('histograms_plot.png')
if __name__ == "__main__":    
    create_histogram("final_general.dat", "equi_width_hist.txt", "equi_depth_hist.txt")
