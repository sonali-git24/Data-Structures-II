def printPowerSet(arr, set_size):
    # Total number of subsets = 2^n
    power_set_size = 2 ** set_size
    
    # Loop through numbers from 0 to 2^n - 1
    for outer in range(power_set_size):
        subset = ""
        for inner in range(set_size):
            # Check if jth bit in i is set
            if outer & (1 << inner):
                subset += str(arr[inner]) + " "
        print("{", subset.strip(), "}")

# Driver code
arr = [1, 2, 3]
printPowerSet(arr, len(arr))

