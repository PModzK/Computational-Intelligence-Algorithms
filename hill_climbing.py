import pandas as pd
from main_functions import *
from collections import deque
import numpy as np
import time

def hill_climbing_result(data, n_iter, iter_type, length_function, neighborhood_function):
    current_order = random_order(len(data))
    current_length = length_function(data, current_order)
    best_order, best_length = current_order, current_length
    iteration = 0
    while iteration < n_iter:
        i, j = random.sample(range(len(data)), 2)
        new_order = neighborhood_function(current_order, i, j)
        new_length = length_function(data, new_order)
        if new_length < best_length:
            best_order, best_length = new_order, new_length
            if iter_type == "improvement":
                iteration = 0
        else:
            if iter_type == "improvement":
                iteration += 1
        if iteration != "improvement" :
            iteration += 1
    return [current_order, current_length]

def compare_hill_climbing(data, filename, iteration_numbers, iteration_types, neighborhood_types, length_function, n_tries):
    dataframe = []
    orders = []
    num_done = 0
    for iter_type in iteration_types:
        n_iters = iteration_numbers[iter_type]
        for n_iter in n_iters:
            for neighborhood_type in neighborhood_types:
                for i in range(0, n_tries):
                    start = time.perf_counter()
                    result = []
                    match neighborhood_type:
                        case "swap":
                            result = hill_climbing_result(data, n_iter, iter_type, length_function, swap_move)
                        case "2opt":
                            result = hill_climbing_result(data, n_iter, iter_type, length_function, two_opt_move)
                        case "insert":
                            result = hill_climbing_result(data, n_iter, iter_type, length_function, insert_move)
                        case _:
                            "Neighborhood type error"
                    end = time.perf_counter()
                    dataframe.append([n_iter, iter_type, neighborhood_type, result[1], end - start])
                    orders.append(result[0])
                    num_done += 1
                    print(num_done)
    df_results = pd.DataFrame(dataframe, columns=["Number of iterations", "Iteration type", "Neighborhood structure", "Result", "Time"])
    df_orders = pd.DataFrame(orders)
    try:
        with pd.ExcelWriter("./results/"+filename, mode="w", engine="openpyxl") as writer:
            df_results.to_excel(writer, sheet_name="Results", index=False, header=True)
            df_orders.to_excel(writer, sheet_name="Order", index=False, header=False)
    except:
        print("excel creation failed")
    np_orders = np.array(orders)
    np.savetxt("./results/orders/orders_"+str(len(data))+".txt", np_orders, fmt='%d', delimiter=' ')