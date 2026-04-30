import random
import math
from utils import distance, tour_length

def greedy_tsp(cities):
    n = len(cities)
    start = random.randint(0, n-1)
    tour = [start]
    unvisited = set(range(n))
    unvisited.remove(start)
    
    while unvisited:
        current = tour[-1]
        nearest = min(unvisited, key=lambda city: distance(cities[current], cities[city]))
        tour.append(nearest)
        unvisited.remove(nearest)
    
    return tour

def local_search_tsp(cities, max_iter=50): 
    n = len(cities)
    tour = greedy_tsp(cities)
    improved = True
    iteration = 0
    
    while improved and iteration < max_iter:
        improved = False
        iteration += 1
        for i in range(1, n-1):
            for j in range(i+1, n):
                new_tour = tour[:i] + tour[i:j+1][::-1] + tour[j+1:]
                if tour_length(new_tour, cities) < tour_length(tour, cities):
                    tour = new_tour
                    improved = True
                    break
            if improved:
                break
    
    return tour

def simulated_annealing_tsp(cities, T_init=100, T_min=1, alpha=0.95, max_iter=10):
    n = len(cities)
    tour = greedy_tsp(cities)
    best_tour = tour[:]
    best_length = tour_length(best_tour, cities)
    T = T_init
    
    while T > T_min:
        for _ in range(max_iter):
            i = random.randint(1, n-2)
            j = random.randint(i+1, n-1)
            neighbor = tour[:i] + tour[i:j+1][::-1] + tour[j+1:]
            
            current_length = tour_length(tour, cities)
            neighbor_length = tour_length(neighbor, cities)
            delta = neighbor_length - current_length
            
            if delta < 0:
                tour = neighbor[:]
                if neighbor_length < best_length:
                    best_tour = neighbor[:]
                    best_length = neighbor_length
            else:
                prob = math.exp(-delta / T)
                if random.random() < prob:
                    tour = neighbor[:]
        
        T *= alpha
    
    return best_tour

def greedy_tsp_nondeterministic(cities, k=3):
    n = len(cities)
    start = random.randint(0, n-1)
    tour = [start]
    unvisited = set(range(n))
    unvisited.remove(start)
    
    while unvisited:
        current = tour[-1]
        candidates = []
        for city in unvisited:
            dist = distance(cities[current], cities[city])
            candidates.append((city, dist))
        candidates.sort(key=lambda x: x[1])
        k_candidates = candidates[:k]
        chosen = random.choice(k_candidates)[0]
        tour.append(chosen)
        unvisited.remove(chosen)
    
    return tour

def local_search_tsp_best_improvement(cities, max_iter=50):
    n = len(cities)
    tour = greedy_tsp(cities)
    best_length = tour_length(tour, cities)
    improved = True
    iteration = 0
    
    while improved and iteration < max_iter:
        improved = False
        iteration += 1
        best_tour = tour[:]
        
        for i in range(1, n-1):
            for j in range(i+1, n):
                new_tour = tour[:i] + tour[i:j+1][::-1] + tour[j+1:]
                new_length = tour_length(new_tour, cities)
                if new_length < best_length:
                    best_tour = new_tour[:]
                    best_length = new_length
                    improved = True
        
        tour = best_tour
    
    return tour

def create_population_tsp(cities, pop_size=50):
    population = []
    for _ in range(pop_size):
        tour = list(range(len(cities)))
        random.shuffle(tour)
        population.append(tour)
    return population

def crossover_tsp(parent1, parent2):
    n = len(parent1)
    start = random.randint(0, n-1)
    end = random.randint(start+1, n-1)
    
    child = [-1] * n
    child[start:end+1] = parent1[start:end+1]
    
    pos = 0
    for city in parent2:
        if city not in child:
            while child[pos] != -1:
                pos += 1
            child[pos] = city
    return child

def mutate_tsp(tour, mutation_rate=0.01):
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(tour)), 2)
        tour[i], tour[j] = tour[j], tour[i]
    return tour

def genetic_algorithm_tsp(cities, pop_size=50, generations=100, mutation_rate=0.01):
    pop = create_population_tsp(cities, pop_size)
    best_tour = min(pop, key=lambda t: tour_length(t, cities))
    best_length = tour_length(best_tour, cities)
    
    for _ in range(generations):
        fitness = [1 / tour_length(t, cities) for t in pop]
        total_fitness = sum(fitness)
        
        new_pop = []
        while len(new_pop) < pop_size:
            p1 = random.choices(pop, weights=fitness, k=1)[0]
            p2 = random.choices(pop, weights=fitness, k=1)[0]
            child = crossover_tsp(p1, p2)
            child = mutate_tsp(child, mutation_rate)
            new_pop.append(child)
        
        pop = new_pop
        current_best = min(pop, key=lambda t: tour_length(t, cities))
        current_length = tour_length(current_best, cities)
        if current_length < best_length:
            best_tour = current_best
            best_length = current_length
    
    return best_tour