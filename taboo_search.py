import pandas as pd
from main_functions import *
from collections import deque
#Parametry

##liczba iteracji bez poprawy
n_iter_values = [5,10,20]

##długość listy tabu
taboo_list_lengths = [3,5,7]

##rodzaj sąsiedztwa

#Import danych danych
data_48 = pd.read_excel('data/Dane_TSP_48.xlsx', index_col=0).to_numpy()
data_76 = pd.read_excel('data/Dane_TSP_76.xlsx', index_col=0).to_numpy()
data_127 = pd.read_excel('data/Dane_TSP_127.xlsx', index_col=0).to_numpy()

def taboo_search_result(data, n_iter, taboo_list_length, n):
    order = random_order(len(data))
    current_result = Result(order, road_length(data, order))
    best_result = current_result
    taboo_list = deque([], maxlen=taboo_list_length)


def taboo_search_iteration(data, taboo_list, current_result : Result):
    change_options = []
    #Generating possible swaps
    for i in range(0,len(current_result.order)):
        for j in range(i+1, len(current_result.order)+1):
            new_order = swap_order(current_result.order, i, j)
            change_options.append([road_length(data, new_order)-current_result.length, [i,j]])
    change_options = sorted(change_options, key=lambda x: x[0])
