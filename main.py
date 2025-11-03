from taboo_search import *
import pandas as pd
from main_functions import *
#Data import
data_48 = pd.read_excel('data/Dane_TSP_48.xlsx', index_col=0).to_numpy()
data_76 = pd.read_excel('data/Dane_TSP_76.xlsx', index_col=0).to_numpy()
data_127 = pd.read_excel('data/Dane_TSP_127.xlsx', index_col=0).to_numpy()
data_50_20 = pd.read_excel('data/Dane_PFSP_50_20.xlsx', index_col=0).to_numpy()
#Taboo search parameters
N_iter = {
    "48" : [1000, 3000, 5000, 10000],
    "76" : [1000, 3000, 5000, 8000],
    "127" : [2000, 4000, 6000, 8000]
}

taboo_length = {
    "48" : [5, 10, 15, 20],
    "76" : [10, 15, 20, 30],
    "127" : [12, 20, 40, 60]
}

Neighborhood_types = ["swap", "2opt", "insert"]

n_tries = 4

result=task_completion_time(data_50_20, list(range(50)))
print(result)
#compare_taboo_search(data_76, N_iter["127"], taboo_length["127"], Neighborhood_types, n_tries)