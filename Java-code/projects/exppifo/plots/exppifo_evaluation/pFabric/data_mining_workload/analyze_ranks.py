import os
from collections import Counter

# List of lambda values
lambdas = [4000, 6000, 10000, 15000, 22500, 37000, 60000]

# Base path to the files
base_path = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"

# Mapping of queue numbers to words
queue_to_word = {
    0: "ZERO",
    1: "ONE",
    2: "TWO",
    3: "THREE",
    4: "FOUR",
    5: "FIVE",
    6: "SIX",
    7: "SEVEN",
}

for x in lambdas:
    # Construct the file path
    file_path = os.path.join(base_path, str(x), "EXPPIFO", "rank_mapping.csv.log")
    
    # Initialize a Counter for queues
    queue_counts = Counter()
    
    try:
        # Process the file
        with open(file_path, 'r') as file:
            for line in file:
                # Split the line by ',' and extract the queue value
                _, _, queue = line.strip().split(',')
                queue_counts[int(queue)] += 1

        # Construct the output file path
        output_file_path = os.path.join(base_path, str(x), "EXPPIFO", "rank_mapping.dat")

        # Save the results to the output file
        with open(output_file_path, 'w') as output_file:
            for queue_value in range(8):
                # Convert queue_value to its corresponding word
                word = queue_to_word[queue_value]
                output_file.write(f"Queue_{word}: {queue_counts[queue_value]}\n")
        
        print(f"Processed and saved results for lambda {x}")
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except Exception as e:
        print(f"Error processing file {file_path}: {e}")
