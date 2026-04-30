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
    
    solution = greedy_knapsack(weights, values, capacity)
    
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

def greedy_knapsack_nondeterministic(weights, values, capacity, k=3):
    n = len(weights)
    items = [(values[i] / weights[i], weights[i], values[i], i) for i in range(n)]
    items.sort(reverse=True)
    
    solution = [0] * n
    current_weight = 0
    
    while items:
        k_items = items[:min(k, len(items))]
        chosen_item = random.choice(k_items)
        _, w, v, idx = chosen_item
        
        if current_weight + w <= capacity:
            solution[idx] = 1
            current_weight += w
        
        items.remove(chosen_item)
    
    return solution

def create_population_knapsack(n, pop_size=50):
    population = []
    for _ in range(pop_size):
        individual = [random.randint(0, 1) for _ in range(n)]
        population.append(individual)
    return population

def crossover_knapsack(parent1, parent2):
    point = random.randint(1, len(parent1)-1)
    child = parent1[:point] + parent2[point:]
    return child

def mutate_knapsack(individual, mutation_rate=0.01):
    for i in range(len(individual)):
        if random.random() < mutation_rate:
            individual[i] = 1 - individual[i]
    return individual

def genetic_algorithm_knapsack(weights, values, capacity, pop_size=50, generations=100, mutation_rate=0.01):
    n = len(weights)
    pop = create_population_knapsack(n, pop_size)
    
    for ind in pop:
        while total_weight(ind, weights) > capacity:
            nonzero = [i for i, x in enumerate(ind) if x == 1]
            if not nonzero:
                break
            ind[random.choice(nonzero)] = 0
    
    best_solution = max(pop, key=lambda x: total_value(x, values))
    best_value = total_value(best_solution, values)
    
    for _ in range(generations):
        fitness = [total_value(ind, values) for ind in pop]
        total_fitness = sum(fitness)
        
        new_pop = []
        while len(new_pop) < pop_size:
            p1 = random.choices(pop, weights=fitness, k=1)[0]
            p2 = random.choices(pop, weights=fitness, k=1)[0]
            child = crossover_knapsack(p1, p2)
            child = mutate_knapsack(child, mutation_rate)
            while total_weight(child, weights) > capacity:
                nonzero = [i for i, x in enumerate(child) if x == 1]
                if not nonzero:
                    break
                child[random.choice(nonzero)] = 0
            new_pop.append(child)
        
        pop = new_pop
        current_best = max(pop, key=lambda x: total_value(x, values))
        current_value = total_value(current_best, values)
        if current_value > best_value:
            best_solution = current_best
            best_value = current_value
    
    return best_solution

def local_search_knapsack_first_improvement(weights, values, capacity, max_iter=1000):
    n = len(weights)
    solution = greedy_knapsack(weights, values, capacity)
    best_value = total_value(solution, values)
    
    for _ in range(max_iter):
        improved = False
        for i in range(n):
            new_solution = solution[:]
            new_solution[i] = 1 - new_solution[i]
            if total_weight(new_solution, weights) <= capacity:
                new_value = total_value(new_solution, values)
                if new_value > best_value:
                    solution = new_solution
                    best_value = new_value
                    improved = True
                    break  # first improvement
        if not improved:
            break
    return solution