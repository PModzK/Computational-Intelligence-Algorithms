import math

import numpy as np
import pandas as pd
from main_functions import *
import time
import random

# selection functions
def tournament_selection(fitness_values, k=4):
    n = len(fitness_values)
    idx1 = random.sample(range(n), k)
    winner1 = idx1[np.argmin([fitness_values[i] for i in idx1])]

    idx2 = random.sample(range(n), k)
    winner2 = idx2[np.argmin([fitness_values[i] for i in idx2])]
    return winner1, winner2


def roulette_wheel_selection(fitness_values):
    fitness_scores = 1 / np.array(fitness_values)
    cumulative_fitness = np.cumsum(fitness_scores)
    picks = np.random.uniform(0, cumulative_fitness[-1], size=2)
    idx1 = np.searchsorted(cumulative_fitness, picks[0])
    idx2 = np.searchsorted(cumulative_fitness, picks[1])
    return idx1, idx2


def ranking_selection(fitness_values, pressure=1.7):
    fitness_values = np.array(fitness_values)
    size = len(fitness_values)

    # sortujemy indeksy po fitness (rosnąco: najmniejszy fitness → najlepszy)
    sorted_idx = np.argsort(fitness_values)

    # tworzymy rangi: 0 → najlepszy, size-1 → najgorszy
    ranks = np.arange(size)
    probs = (2 - pressure) / size + (2 * (pressure - 1) * ranks) / (size * (size - 1))

    # normalizacja, żeby suma = 1
    probs /= probs.sum()

    # tablica dystrybucji skumulowanej
    cumulative_probs = np.cumsum(probs)

    pick1 = random.random()
    pick2 = random.random()
    idx1 = sorted_idx[np.searchsorted(cumulative_probs, pick1)]
    idx2 = sorted_idx[np.searchsorted(cumulative_probs, pick2)]
    return idx1, idx2

#crossing functions

def crossover_pmx(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))

    child1 = [None] * size
    child2 = [None] * size
    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]
    mapping1 = {parent2[i]: parent1[i] for i in range(start, end)}
    mapping2 = {parent1[i]: parent2[i] for i in range(start, end)}

    def fill(child, parent, mapping):
        for i in range(size):
            if child[i] is None:
                gene = parent[i]
                tries = 0
                max_tries = size
                while gene in mapping and tries < max_tries:
                    gene = mapping[gene]
                    tries += 1
                if gene in child:
                    for g in parent:
                        if g not in child:
                            gene = g
                            break
                child[i] = gene
        return child

    child1 = fill(child1, parent2, mapping1)
    child2 = fill(child2, parent1, mapping2)
    return child1, child2


def crossover_mkx(parent1, parent2):
    size = len(parent1)

    mask1 = [random.choice([0, 1]) for _ in range(size)]
    mask2 = [random.choice([0, 1]) for _ in range(size)]
    child1 = [None] * size
    child2 = [None] * size
    child1_set = set()
    child2_set = set()

    for i in range(size):
        if mask1[i] == 1:
            child1[i] = parent1[i]
            child1_set.add(parent1[i])
        if mask2[i] == 1:
            child2[i] = parent2[i]
            child2_set.add(parent2[i])

    parent1_idx = 0
    parent2_idx = 0
    for i in range(size):
        if child1[i] is None:
            while parent2[parent2_idx] in child1_set:
                parent2_idx += 1
            child1[i] = parent2[parent2_idx]
            child1_set.add(parent2[parent2_idx])
            parent2_idx += 1
        if child2[i] is None:
            while parent1[parent1_idx] in child2_set:
                parent1_idx += 1
            child2[i] = parent1[parent1_idx]
            child2_set.add(parent1[parent1_idx])
            parent1_idx += 1
    return child1, child2

def crossover_ox(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child1 = [None] * size
    child2 = [None] * size
    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]
    child1_set = set(parent1[start:end])
    child2_set = set(parent2[start:end])

    i = end % size
    parent1_idx = end % size
    parent2_idx = end % size

    while i != start:
        while parent2[parent2_idx] in child1_set:
            parent2_idx = (parent2_idx + 1) % size
        child1[i] = parent2[parent2_idx]
        child1_set.add(parent2[parent2_idx])
        parent2_idx = (parent2_idx + 1) % size
        while parent1[parent1_idx] in child2_set:
            parent1_idx = (parent1_idx + 1) % size
        child2[i] = parent1[parent1_idx]
        child2_set.add(parent1[parent1_idx])
        parent1_idx = (parent1_idx + 1) % size
        i = (i + 1) % size

    return child1, child2

# mutation function

def mutate(child, mutation_rate):
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(child)), 2)
        child = swap_move(child, i, j)
    return child


def genetic_algorithm_result(data, n_generations, generation_count_type, population_size, selection_function, crossover_function, length_function, survivor_percentage=0.2, mutation_rate=0.05):
    data_length = len(data)
    generation = 0
    population = [random_order(data_length) for _ in range(population_size)]
    pop_fitness_values = np.array([length_function(data, ind) for ind in population])
    best_idx = np.argmin(pop_fitness_values)
    best_order = population[best_idx].copy()
    best_length = pop_fitness_values[best_idx]
    while generation < n_generations:
        survivor_indices = np.argsort(pop_fitness_values)[:math.ceil(population_size * survivor_percentage)]
        survivors = [population[i] for i in survivor_indices]
        new_population = survivors.copy()

        while len(new_population) < population_size:
            idx1, idx2 = selection_function(pop_fitness_values)
            parent1 = population[idx1]
            parent2 = population[idx2]
            child1, child2 = crossover_function(parent1, parent2)
            new_population.append(mutate(child1, mutation_rate))
            new_population.append(mutate(child2, mutation_rate))

        population = new_population
        pop_fitness_values = np.array([length_function(data, ind) for ind in population])
        best_idx = np.argmin(pop_fitness_values)
        best_child = population[best_idx].copy()
        best_child_length = pop_fitness_values[best_idx].copy()
        generation += 1
        if best_child_length < best_length:
            best_order, best_length = best_child.copy(), best_child_length
            if generation_count_type == "improvement":
                generation = 0

    return [best_order, best_length]


def compare_genetic_alg(data, filename, iteration_numbers, population_size, iteration_type, selection_types, crossover_types, length_function, n_tries):
    dataframe = []
    orders = []
    num_done = 0
    for selection_function in selection_types:
        for n_iter in iteration_numbers:
            for crossover_function in crossover_types:
                for i in range(n_tries):
                    start = time.perf_counter()
                    result = genetic_algorithm_result(data, n_iter, iteration_type, population_size, selection_function,
                                                      crossover_function, length_function)
                    end = time.perf_counter()
                    dataframe.append([n_iter, selection_function.__name__, crossover_function.__name__, result[1], end - start])
                    order = result[0].copy()
                    for k in range(len(order)):
                        order[k] += 1
                    orders.append(order)
                    num_done += 1
                    print(num_done, result[1])
    df_results = pd.DataFrame(dataframe, columns=["Number of generations", "Selection function", "Crossover function", "Result", "Time"])
    df_orders = pd.DataFrame(orders)
    try:
        with pd.ExcelWriter("./results/"+filename, mode="w", engine="openpyxl") as writer:
            df_results.to_excel(writer, sheet_name="Results", index=False, header=True)
            df_orders.to_excel(writer, sheet_name="Order", index=False, header=False)
    except Exception as e:
        print("Excel creation failed:", e)