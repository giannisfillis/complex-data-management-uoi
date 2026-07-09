# Giannis Fillis AM:5380

from estimate_hist import parse_ew_hist, parse_ed_hist, estimate_count, calculate_actual_count

def run_experiments():
    
    ew_bins = parse_ew_hist("equi_width_hist.txt")
    ed_bins = parse_ed_hist("equi_depth_hist.txt")
    
    test_cases = [
        (19, 22), # small width, young people
        (30, 40), # normal width, grown ups
        (68, 80), # old people, few data
        (15, 67), # big width, almost all 
        (25, 31) # small width, a lot of people 
    ]
    
    total_ew_error = 0
    total_ed_error = 0
    
    # performing the tests
    for a, b in test_cases:
    
        estimation_ew = estimate_count(ew_bins, a, b)
        estimation_ed = estimate_count(ed_bins, a, b)
    
        actual_count = calculate_actual_count("final_general.dat", a, b)
    
        err_ew = abs(estimation_ew - actual_count)
        err_ed = abs(estimation_ed - actual_count)
        
        total_ew_error += err_ew
        total_ed_error += err_ed
        
        print(f"[{a}, {b}] | actual result : {actual_count} | Estimated result (Equi_width) : {estimation_ew} | Estimated result (Equi_depth) : {estimation_ed} | Error (Equi_width) : {err_ew} | Error (Equi_depth) : {err_ed}")
        print("-"*90) 
    num_cases = len(test_cases)
    avg_ew_error = total_ew_error / num_cases
    avg_ed_error = total_ed_error / num_cases
        
    print(f"Average error equi_width: {avg_ew_error: .2f}")
    print(f"Average error equi_depth: {avg_ed_error: .2f}")
	
if __name__ == "__main__":
	run_experiments()