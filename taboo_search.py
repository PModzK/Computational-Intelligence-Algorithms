import pandas as pd
from main_functions import *
from collections import deque
import numpy as np
import time

def taboo_search_result(data, n_iter, taboo_list_length, neighborhood: str, length_function, iter_type):
    current_order = random_order(len(data))
    current_length = length_function(data, current_order)
    best_order, best_length = current_order.copy(), current_length
    taboo_list = deque([], maxlen=taboo_list_length)
    iteration = 0
    while iteration < n_iter:
        match neighborhood:
            case "swap":
                change = ts_iteration_swap(data, taboo_list, current_order, best_length, length_function)
                current_order = swap_move(current_order, change[0], change[1])
                taboo_list.append(change)
            case "2opt":
                change = ts_iteration_2opt(data, taboo_list, current_order, best_length, length_function)
                current_order = two_opt_move(current_order, change[0], change[1])
                taboo_list.append(change)
            case "insert":
                change = ts_iteration_insert(data, taboo_list, current_order, best_length, length_function)
                current_order = insert_move(current_order, change[0], change[1])
                taboo_list.append(change)
            case _:
                "Neighborhood type error"
        current_length = length_function(data, current_order)
        iteration += 1
        if best_length > current_length:
            best_length = current_length.copy()
            best_order = current_order.copy()
            if iter_type == "improvement":
                iteration = 0
    return [best_order, best_length]

def ts_iteration_swap(data, taboo_list, current_order, best_length, length_function):
    change_options = []
    #Generating possible swaps
    for i in range(0,len(current_order)-1):
        for j in range(i+1, len(current_order)):
            new_order = swap_move(current_order, i, j)
            change_options.append([length_function(data, new_order), [i,j]])
    change_options = sorted(change_options, key=lambda x: x[0])
    # checking options
    for option in change_options:
        if option[1] not in taboo_list:
            return option[1]
        else:
            if option[0] < best_length:
                return option[1]
        continue
    return None

def ts_iteration_2opt(data, taboo_list, current_order, best_length, length_function):
    change_options = []
    #Generating possible swaps
    for i in range(0,len(current_order)-1):
        for j in range(i+1, len(current_order)):
            new_order = two_opt_move(current_order, i, j)
            change_options.append([length_function(data, new_order), [i,j]])
    change_options = sorted(change_options, key=lambda x: x[0])
    # checking options
    for option in change_options:
        if option[1] not in taboo_list:
            return option[1]
        else:
            if option[0] < best_length:
                return option[1]
        continue
    return None

def ts_iteration_insert(data, taboo_list, current_order, best_length, length_function):
    change_options = []
    #Generating possible inserts
    for i in range(0,len(current_order)):
        for j in range(0, len(current_order)):
            if i!=j:
                new_order = insert_move(current_order, i, j)
                change_options.append([length_function(data, new_order), [i,j]])
    change_options = sorted(change_options, key=lambda x: x[0])
    #checking options
    for option in change_options:
        if option[1] not in taboo_list:
            return option[1]
        else:
            if option[0] < best_length:
                return option[1]
        continue
    return None

def compare_taboo_search(data, filename, iteration_numbers, iter_type, taboo_list_lengths, neighborhood_types, n_tries, length_function):
    dataframe = []
    orders = []
    num_done = 0
    for n_iter in iteration_numbers:
        for taboo_list_length in taboo_list_lengths:
            for neighborhood_type in neighborhood_types:
                for i in range(0,n_tries):
                    start = time.perf_counter()
                    result = taboo_search_result(data, n_iter, taboo_list_length, neighborhood_type, length_function, iter_type)
                    end = time.perf_counter()
                    dataframe.append([n_iter, taboo_list_length, neighborhood_type, result[1], end - start])
                    orders.append(result[0])
                    num_done += 1
                    print(num_done)
    df_results = pd.DataFrame(dataframe, columns=["Number of iterations", "Taboo list length", "Neighborhood structure", "Result", "Time"])
    df_orders = pd.DataFrame(orders)
    try:
        with pd.ExcelWriter("./results/"+filename, mode="w", engine="openpyxl") as writer:
            df_results.to_excel(writer, sheet_name="Results", index=False, header=True)
            df_orders.to_excel(writer, sheet_name="Order", index=False, header=False)
    except:
        print("excel creation failed")
    np_orders = np.array(orders)
    np.savetxt("./results/orders/orders_"+str(len(data))+".txt", np_orders, fmt='%d', delimiter=' ')