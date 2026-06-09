import math
import random
from .fitness import calculate_fitness
from .hill_climbing import get_neighbor

def simulated_annealing(initial_schedule, courses_info, rooms, timeslots, 
                        t0=100.0, cooling_rate=0.95, min_temp=0.1, max_iter=1000):
    current = initial_schedule
    current_fitness = calculate_fitness(current, courses_info)
    
    best_overall = current
    best_fitness = current_fitness
    
    temp = t0
    history = [{'iteration': 0, 'fitness': current_fitness, 'temperature': temp, 'probability': 1.0}]
    
    for i in range(max_iter):
        if temp < min_temp or current_fitness == 100:
            break
            
        neighbor = get_neighbor(current, rooms, timeslots)
        neighbor_fitness = calculate_fitness(neighbor, courses_info)
        
        delta_e = neighbor_fitness - current_fitness
        
        accepted = False
        prob = 1.0
        if delta_e > 0:
            accepted = True
        else:
            prob = math.exp(delta_e / temp)
            if random.random() < prob:
                accepted = True
                
        if accepted:
            current = neighbor
            current_fitness = neighbor_fitness
            
            if current_fitness > best_fitness:
                best_fitness = current_fitness
                best_overall = current
                
        temp *= cooling_rate
        history.append({
            'iteration': i+1, 
            'fitness': current_fitness, 
            'temperature': temp, 
            'probability': prob if not accepted or delta_e <= 0 else 1.0
        })
        
    return best_overall, best_fitness, history
