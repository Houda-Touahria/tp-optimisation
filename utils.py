import math
import random
import urllib.request

def generate_knapsack_data(n):
    weights = [random.randint(1, 10) for _ in range(n)]
    values = [random.randint(1, 10) for _ in range(n)]
    capacity = int(1.25 * n)
    return weights, values, capacity

def total_weight(solution, weights):
    return sum(weights[i] for i in range(len(solution)) if solution[i] == 1)

def total_value(solution, values):
    return sum(values[i] for i in range(len(solution)) if solution[i] == 1)

def read_tsplib(filename):
    cities = []
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    in_coords = False
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        if line == "NODE_COORD_SECTION":
            in_coords = True
            continue
        
        if line == "EOF":
            break
        
        if in_coords:
            parts = line.split()
            if len(parts) >= 3:
                try:
                    x = float(parts[1])
                    y = float(parts[2])
                    cities.append((x, y))
                except ValueError:
                    continue
    
    return cities

def distance(city1, city2):
    return math.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)

def tour_length(tour, cities):
    total = 0
    n = len(tour)
    for i in range(n):
        total += distance(cities[tour[i]], cities[tour[(i+1) % n]])
    return total