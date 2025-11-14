import random
import numpy as np


def road_length(data, order):
    order = np.array(order)
    return np.sum(data[order, np.roll(order, -1)])

def task_completion_time(data, order, generation=None):
    data = np.array(data)
    data = data[order]
    n, m = data.shape
    completion = np.zeros((n, m))
    completion[0] = np.cumsum(data[0])

    for i in range(1, n):
        new_row = np.zeros(m)
        new_row[0] = completion[i-1, 0] + data[i, 0]
        for j in range(1, m):
            new_row[j] = data[i, j] + max(completion[i-1, j], new_row[j-1])
        completion[i] = new_row

    return completion[-1, -1]

def random_order(n):
    order = list(range(n))
    random.shuffle(order)
    return order

def swap_move(order, index1, index2):
    new_order = order.copy()
    new_order[index1], new_order[index2] = new_order[index2], new_order[index1]
    return new_order

def two_opt_move(order, index1, index2):
    if index1 > index2:
        index1, index2 = index2, index1
    new_order = order.copy()
    new_order[index1:index2 + 1] = reversed(order[index1:index2 + 1])
    return new_order

def insert_move(order, index1, index2):
    new_order = order.copy()
    new_order.insert(index2, new_order.pop(index1))
    return new_order




