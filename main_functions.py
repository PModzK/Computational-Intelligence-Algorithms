import random

class Result:
    order = []

    def __init__(self, order, length):
        self.order = order
        self.length = length

def road_length(data, order):
    length = 0
    for i in range(0, len(order)-1):
        length += data[order[i]][order[i+1]]
    return length + data[order[-1]][order[0]]

def task_completion_time(data, order):
    time_df = []
    m = len(data[0])
    time_df.append(data[order[0]].copy())
    for i in range(1, m):
        time_df[0][i] += time_df[0][i-1]
    for i in range(1, len(order)):
        row = [data[order[i]][0]+time_df[i-1][0]]
        for j in range(1, m):
            row.append(data[order[i]][j]+max(row[j-1], time_df[i-1][j]))
        time_df.append(row)
    return time_df[-1][-1]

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




