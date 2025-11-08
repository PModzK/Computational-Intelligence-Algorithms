from taboo_search import *
from main_functions import *
import pandas as pd

#Data import
data_48 = pd.read_excel('data/Dane_TSP_48.xlsx', index_col=0).to_numpy()
data_76 = pd.read_excel('data/Dane_TSP_76.xlsx', index_col=0).to_numpy()
data_127 = pd.read_excel('data/Dane_TSP_127.xlsx', index_col=0).to_numpy()
data_50_20 = pd.read_excel('data/Dane_PFSP_50_20.xlsx', index_col=0).to_numpy()
#Taboo search parameters
N_iter = {
    "48" : [1000, 3000, 5000, 10000],
    "76" : [1000, 3000, 5000, 8000],
    "127" : [1000, 3000, 5000, 8000],
    "50_20" : [500, 1000, 2500, 5000],
}

taboo_length = {
    "48" : [5, 10, 15, 20],
    "76" : [10, 15, 20, 30],
    "127" : [12, 20, 40, 60],
    "50_20" : [10, 15, 20, 25],
}

Neighborhood_types = ["swap", "2opt", "insert"]

n_tries = 5

compare_taboo_search(data_50_20, "results_50_20.xlsx", N_iter["50_20"], taboo_length["50_20"], Neighborhood_types, n_tries, task_completion_time)