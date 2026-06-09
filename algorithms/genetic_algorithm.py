import random
import copy
from .fitness import calculate_fitness

def generate_individual(courses_info, rooms, timeslots):
    schedule = []
    for c_id in courses_info.keys():
        ts = random.choice(timeslots)
        schedule.append({
            'course_id': c_id,
            'room_id': random.choice(rooms),
            'timeslot_id': ts['id'],
            'day': ts['day'],
            'time_idx': ts['time_idx']
        })
    return schedule

def tournament_selection(population, fitnesses, k=3):
    best_idx = -1
    best_fit = -9999
    for _ in range(k):
        idx = random.randint(0, len(population) - 1)
        if fitnesses[idx] > best_fit:
            best_fit = fitnesses[idx]
            best_idx = idx
    return population[best_idx]

def single_point_crossover(parent1, parent2):
    if len(parent1) < 2:
        return parent1, parent2
    pt = random.randint(1, len(parent1) - 1)
    child1 = parent1[:pt] + parent2[pt:]
    child2 = parent2[:pt] + parent1[pt:]
    return child1, child2

def random_slot_mutation(individual, rooms, timeslots, mutation_rate=0.1):
    mutated = copy.deepcopy(individual)
    for gene in mutated:
        if random.random() < mutation_rate:
            if random.random() < 0.5:
                gene['room_id'] = random.choice(rooms)
            else:
                ts = random.choice(timeslots)
                gene['timeslot_id'] = ts['id']
                gene['day'] = ts['day']
                gene['time_idx'] = ts['time_idx']
    return mutated

def genetic_algorithm(courses_info, rooms, timeslots, 
                      pop_size=50, max_gen=100, crossover_rate=0.8, mutation_rate=0.1):
    # Initialize population
    population = [generate_individual(courses_info, rooms, timeslots) for _ in range(pop_size)]
    
    best_overall = None
    best_fitness = -9999
    history = []
    
    for gen in range(max_gen):
        fitnesses = [calculate_fitness(ind, courses_info) for ind in population]
        
        # Track stats
        current_best_fit = max(fitnesses)
        current_avg_fit = sum(fitnesses) / len(fitnesses)
        best_idx = fitnesses.index(current_best_fit)
        
        if current_best_fit > best_fitness:
            best_fitness = current_best_fit
            best_overall = copy.deepcopy(population[best_idx])
            
        history.append({
            'generation': gen,
            'best_fitness': current_best_fit,
            'avg_fitness': current_avg_fit
        })
        
        if best_fitness == 100:
            break
            
        # Selection & Reproduction
        new_population = []
        
        # Elitism: keep best 2
        sorted_indices = sorted(range(len(fitnesses)), key=lambda k: fitnesses[k], reverse=True)
        new_population.append(copy.deepcopy(population[sorted_indices[0]]))
        new_population.append(copy.deepcopy(population[sorted_indices[1]]))
        
        while len(new_population) < pop_size:
            p1 = tournament_selection(population, fitnesses)
            p2 = tournament_selection(population, fitnesses)
            
            c1, c2 = copy.deepcopy(p1), copy.deepcopy(p2)
            if random.random() < crossover_rate:
                c1, c2 = single_point_crossover(c1, c2)
                
            c1 = random_slot_mutation(c1, rooms, timeslots, mutation_rate)
            c2 = random_slot_mutation(c2, rooms, timeslots, mutation_rate)
            
            new_population.append(c1)
            if len(new_population) < pop_size:
                new_population.append(c2)
                
        population = new_population
        
    return best_overall, best_fitness, history
