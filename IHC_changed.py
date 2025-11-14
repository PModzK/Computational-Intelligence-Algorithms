import pandas as pd
from main_functions import *
import time

def get_changes(x, data_length):
    changes = []
    for _ in range(x):
        a, b = random.sample(range(data_length), 2)
        changes.append([a, b])
    return changes

def jump_hill_climbing_result(data, n_iter, iter_type, length_function, neighborhood_function, trail_depth, trail_num):
    current_order = random_order(len(data))
    current_length = length_function(data, current_order)
    iteration = 0
    while iteration < n_iter:
        destinations = []
        for _ in range(trail_num):
            changes = get_changes(trail_depth, len(data))
            new_order = current_order.copy()
            for change in changes:
                new_order = neighborhood_function(new_order, change[0], change[1])
            destinations.append(new_order)
        destination_lengths = np.array([length_function(data, dest) for dest in destinations])
        best_idx = np.argmin(destination_lengths)
        new_length = destination_lengths[best_idx]
        new_order = destinations[best_idx]
        iteration +=  1
        if new_length < current_length:
            current_order, current_length = new_order.copy(), new_length
            if iter_type == "improvement":
                iteration = 0
    return [current_order, current_length]

def compare_jump_hill_climbing(data, filename, iteration_number, iteration_type, neighborhood_types, length_function, trail_depths, trail_nums,n_tries):
    dataframe = []
    orders = []
    num_done = 0
    for trail_depth in trail_depths:
        for trail_num in trail_nums:
            for neighborhood_type in neighborhood_types:
                for i in range(n_tries):
                    start = time.perf_counter()
                    result = []
                    match neighborhood_type:
                        case "swap":
                            result = jump_hill_climbing_result(data, iteration_number, iteration_type, length_function, swap_move, trail_depth, trail_num)
                        case "2opt":
                            result = jump_hill_climbing_result(data, iteration_number, iteration_type, length_function, two_opt_move, trail_depth, trail_num)
                        case "insert":
                            result = jump_hill_climbing_result(data, iteration_number, iteration_type, length_function, insert_move, trail_depth, trail_num)
                        case _:
                            print("Neighborhood type error")
                    end = time.perf_counter()
                    dataframe.append([trail_num, trail_depth, neighborhood_type, result[1], end - start])
                    orders.append(result[0])
                    num_done += 1
                    print(num_done)
    df_results = pd.DataFrame(dataframe, columns=["Number of trails", "Trail depth", "Neighborhood structure", "Result", "Time"])
    df_orders = pd.DataFrame(orders)
    try:
        with pd.ExcelWriter("./results/"+filename, mode="w", engine="openpyxl") as writer:
            df_results.to_excel(writer, sheet_name="Results", index=False, header=True)
            df_orders.to_excel(writer, sheet_name="Order", index=False, header=False)
    except:
        print("excel creation failed")