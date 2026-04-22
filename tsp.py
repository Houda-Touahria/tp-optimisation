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

def local_search_tsp(cities, max_iter=1000):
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

def simulated_annealing_tsp(cities, T_init=100, T_min=1, alpha=0.95, max_iter=100):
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