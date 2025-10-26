import random

class Result:
    order = []

    def __init__(self, order, length):
        self.order = order
        self.length = length

def road_length(data, order):
    length = 0
    for i in range(0, len(order)):
        if i == len(order) - 1:
            length += data[order[i]][order[1]]
            break
        length += data[order[i]][order[i+1]]
    return length

def random_order(n):
    return random.shuffle(list(range(1, n + 1)))

def swap_order(order, index1, index2):
    order[index1], order[index2] = order[index2], order[index1]
    return order