import random
import math
from utils import total_weight, total_value

def greedy_knapsack(weights, values, capacity):
    n = len(weights)
    items = [(values[i] / weights[i], weights[i], values[i], i) for i in range(n)]
    items.sort(reverse=True)
    
    solution = [0] * n
    current_weight = 0
    
    for ratio, w, v, idx in items:
        if current_weight + w <= capacity:
            solution[idx] = 1
            current_weight += w
    
    return solution

def local_search_knapsack(weights, values, capacity, max_iter=1000):
    n = len(weights)
    
    solution = [random.randint(0, 1) for _ in range(n)]
    while total_weight(solution, weights) > capacity:
        solution = [random.randint(0, 1) for _ in range(n)]
    
    best_solution = solution[:]
    best_value = total_value(best_solution, values)
    
    for _ in range(max_iter):
        improved = False
        for i in range(n):
            new_solution = best_solution[:]
            new_solution[i] = 1 - new_solution[i]
            
            if total_weight(new_solution, weights) <= capacity:
                new_value = total_value(new_solution, values)
                if new_value > best_value:
                    best_solution = new_solution[:]
                    best_value = new_value
                    improved = True
        
        if not improved:
            break
    
    return best_solution

def simulated_annealing_knapsack(weights, values, capacity, T_init=100, T_min=1, alpha=0.95, max_iter=100):
    n = len(weights)
    
    solution = [random.randint(0, 1) for _ in range(n)]
    while total_weight(solution, weights) > capacity:
        solution = [random.randint(0, 1) for _ in range(n)]
    
    best_solution = solution[:]
    best_value = total_value(best_solution, values)
    T = T_init
    
    while T > T_min:
        for _ in range(max_iter):
            neighbor = solution[:]
            i = random.randint(0, n-1)
            neighbor[i] = 1 - neighbor[i]
            
            if total_weight(neighbor, weights) > capacity:
                continue
            
            current_value = total_value(solution, values)
            neighbor_value = total_value(neighbor, values)
            delta = neighbor_value - current_value
            
            if delta > 0:
                solution = neighbor[:]
                if neighbor_value > best_value:
                    best_solution = neighbor[:]
                    best_value = neighbor_value
            else:
                prob = math.exp(delta / T)
                if random.random() < prob:
                    solution = neighbor[:]
        
        T *= alpha
    
    return best_solution