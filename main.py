from taboo_search import *
import pandas as pd
from main_functions import *
from hill_climbing import compare_hill_climbing
from genetic import *

#Data import
data_48 = pd.read_excel('data/Dane_TSP_48.xlsx', index_col=0).to_numpy()
data_76 = pd.read_excel('data/Dane_TSP_76.xlsx', index_col=0).to_numpy()
data_127 = pd.read_excel('data/Dane_TSP_127.xlsx', index_col=0).to_numpy()
data_50_20 = pd.read_excel('data/Dane_PFSP_50_20.xlsx', index_col=0).to_numpy()
data_100_10 = pd.read_excel('data/Dane_PFSP_100_10.xlsx', index_col=0).to_numpy()
data_200_10 = pd.read_excel('data/Dane_PFSP_200_10.xlsx', index_col=0).to_numpy()
#Taboo search parameters
N_iter = {
    "48" : [1000, 3000, 5000, 10000],
    "76" : [1000, 3000, 5000, 8000],
    "27" : [1000, 3000, 5000, 8000],
    "50_20" : [500, 1000, 2500, 5000],
    "200_10" : [500, 1000, 2500, 5000],

}

IHC_N_iter = {
    "48" : {
        "improvement": [500, 1000, 1500, 2000],
        "normal": [5000, 10000, 15000, 20000]
    },
    "76" : {
        "improvement": [1000, 2000, 3000, 4000],
        "normal": [10000, 20000, 30000, 40000]
    },
    "127" : {
        "improvement": [2000, 4000, 6000, 8000],
        "normal": [20000, 40000, 60000, 80000]
    },
    "50_20" : {
        "improvement": [500, 1000, 1500, 2000],
        "normal": [5000, 10000, 15000, 20000]
    },
    "100_10" : {
        "improvement": [2000, 4000, 6000, 8000],
        "normal": [20000, 40000, 60000, 80000]
    },
    "200_10": {
        "improvement": [3500, 7000, 11500, 15000],
        "normal": [35000, 70000, 115000, 150000]
    },
}

iteration_types = ["improvement", "normal"]

taboo_length = {
    "48" : [5, 10, 15, 20],
    "76" : [10, 15, 20, 30],
    "127" : [12, 20, 40, 60],
    "50_20" : [10, 15, 20, 25],
    "200_10" : [20, 35, 50, 80],
}

Neighborhood_types = ["swap", "2opt", "insert"]

selection_functions = [tournament_selection, roulette_wheel_selection, ranking_selection]
crossover_functions = [crossover_pmx, crossover_ox, crossover_mkx]

n_tries = 5
multistart = 50

genetic_N_iter = {
    "48" : [400, 600, 800, 1000],
    "76" : [1400, 1600, 1800, 2000],
    "127" : [2500, 2750, 3000, 3250],
    "100_10" : [40, 80, 120, 160],
    "200_10" : [50, 100, 150, 200],
}

population_sizes = {
    "48" : 100,
    "76" : 200,
    "127" : 300,
    "100_10" : 300,
    "200_10": 400
}

compare_genetic_alg(data_48, "results_GA_48.xlsx", genetic_N_iter["48"], population_sizes["48"], "normal", selection_functions, crossover_functions, road_length, n_tries)
compare_genetic_alg(data_76, "results_GA_76.xlsx", genetic_N_iter["76"], population_sizes["76"], "normal", selection_functions, crossover_functions, road_length, n_tries)
compare_genetic_alg(data_127, "results_GA_127.xlsx", genetic_N_iter["127"], population_sizes["127"], "normal", selection_functions, crossover_functions, road_length, n_tries)
compare_genetic_alg(data_200_10, "results_GA_200_10.xlsx", genetic_N_iter["200_10"], population_sizes["200_10"], "improvement", selection_functions, crossover_functions, task_completion_time, n_tries)
