import random
import numpy as np


def road_length(data, order):
    order = np.array(order)
    return np.sum(data[order, np.roll(order, -1)])

def task_completion_time_np(data, order):
    data = np.array(data)
    data = data[order]
    n, m = data.shape

    completion = np.zeros((n, m))
    completion[0] = np.cumsum(data[0])
    for i in range(1, n):
        completion[i, 0] = completion[i - 1, 0] + data[i, 0]
        completion[i, 1:] = np.maximum(completion[i - 1, 1:], completion[i, :-1]) + data[i, 1:]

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




