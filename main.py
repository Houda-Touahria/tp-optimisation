import os
import time
from utils import generate_knapsack_data, total_value, read_tsplib, tour_length
from knapsack import greedy_knapsack, local_search_knapsack, simulated_annealing_knapsack
from tsp import greedy_tsp, local_search_tsp, simulated_annealing_tsp

if not os.path.exists("data"):
    os.makedirs("data")

print("=" * 70)
print("PROBLEME DU SAC A DOS (KNAPSACK)")
print("=" * 70)

knapsack_sizes = [50, 100, 200, 500]

for n in knapsack_sizes:
    print(f"\n n = {n}")
    print("-" * 50)
    
    weights, values, capacity = generate_knapsack_data(n)
    print(f"   Capacite: {capacity}")
    
    start = time.time()
    sol_g = greedy_knapsack(weights, values, capacity)
    time_g = time.time() - start
    val_g = total_value(sol_g, values)
    print(f"   Greedy           : {val_g} (temps: {time_g:.3f}s)")
    
    start = time.time()
    sol_ls = local_search_knapsack(weights, values, capacity)
    time_ls = time.time() - start
    val_ls = total_value(sol_ls, values)
    print(f"   Local Search     : {val_ls} (temps: {time_ls:.3f}s) | Gain: +{val_ls - val_g}")
    
    start = time.time()
    sol_sa = simulated_annealing_knapsack(weights, values, capacity)
    time_sa = time.time() - start
    val_sa = total_value(sol_sa, values)
    print(f"   Simulated Annealing: {val_sa} (temps: {time_sa:.3f}s) | Gain: +{val_sa - val_g}")

print("\n" + "=" * 70)
print("PROBLEME DU VOYAGEUR DE COMMERCE (TSP)")
print("=" * 70)

filepath = "data/bier127.tsp"

try:
    cities = read_tsplib(filepath)
    n = len(cities)
    print(f"\n Bier127 - {n} villes")
    print("-" * 50)
    
    start = time.time()
    tour_g = greedy_tsp(cities)
    time_g = time.time() - start
    len_g = tour_length(tour_g, cities)
    print(f"   Greedy           : {len_g:.2f} (temps: {time_g:.3f}s)")
    
    start = time.time()
    tour_ls = local_search_tsp(cities)
    time_ls = time.time() - start
    len_ls = tour_length(tour_ls, cities)
    gain_ls = len_g - len_ls
    print(f"   Local Search     : {len_ls:.2f} (temps: {time_ls:.3f}s) | Gain: {gain_ls:.2f}")
    
    start = time.time()
    tour_sa = simulated_annealing_tsp(cities)
    time_sa = time.time() - start
    len_sa = tour_length(tour_sa, cities)
    gain_sa = len_g - len_sa
    print(f"   Simulated Annealing: {len_sa:.2f} (temps: {time_sa:.3f}s) | Gain: {gain_sa:.2f}")
    
    print("\n" + "=" * 50)
    print("RESUME DES RESULTATS")
    print("=" * 50)
    print(f"   Greedy              : {len_g:.2f}")
    print(f"   Local Search        : {len_ls:.2f} (gain: {gain_ls:.2f})")
    print(f"   Simulated Annealing : {len_sa:.2f} (gain: {gain_sa:.2f})")
    
except FileNotFoundError:
    print(f" Erreur: {filepath} non trouve")
except Exception as e:
    print(f" Erreur: {e}")

print("\n" + "=" * 70)
print("TP TERMINE")
print("=" * 70)