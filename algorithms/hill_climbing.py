import random
import copy
from .fitness import calculate_fitness

def get_neighbor(schedule, rooms, timeslots):
    """ Generate a neighboring schedule by randomly changing one course's timeslot or room """
    neighbor = copy.deepcopy(schedule)
    idx = random.randint(0, len(neighbor) - 1)
    
    if random.random() < 0.5:
        # Change room
        neighbor[idx]['room_id'] = random.choice(rooms)
    else:
        # Change timeslot
        ts = random.choice(timeslots)
        neighbor[idx]['timeslot_id'] = ts['id']
        neighbor[idx]['day'] = ts['day']
        neighbor[idx]['time_idx'] = ts['time_idx']
        
    return neighbor

def simple_hill_climbing(initial_schedule, courses_info, rooms, timeslots, max_iter=1000):
    current = initial_schedule
    current_fitness = calculate_fitness(current, courses_info)
    history = [{'iteration': 0, 'fitness': current_fitness}]
    
    for i in range(max_iter):
        if current_fitness == 100:
            break
            
        neighbor = get_neighbor(current, rooms, timeslots)
        neighbor_fitness = calculate_fitness(neighbor, courses_info)
        
        # Simple HC: accept first strictly better neighbor
        if neighbor_fitness > current_fitness:
            current = neighbor
            current_fitness = neighbor_fitness
            
        history.append({'iteration': i+1, 'fitness': current_fitness})
        
    return current, current_fitness, history

def steepest_ascent_hill_climbing(initial_schedule, courses_info, rooms, timeslots, max_iter=100):
    current = initial_schedule
    current_fitness = calculate_fitness(current, courses_info)
    history = [{'iteration': 0, 'fitness': current_fitness}]
    
    for i in range(max_iter):
        if current_fitness == 100:
            break
            
        best_neighbor = None
        best_neighbor_fitness = -9999
        
        # Generate 50 neighbors to evaluate "all" landscape locally
        for _ in range(50):
            neighbor = get_neighbor(current, rooms, timeslots)
            n_fit = calculate_fitness(neighbor, courses_info)
            if n_fit > best_neighbor_fitness:
                best_neighbor = neighbor
                best_neighbor_fitness = n_fit
                
        if best_neighbor_fitness > current_fitness:
            current = best_neighbor
            current_fitness = best_neighbor_fitness
        else:
            # Reached local optimum
            break
            
        history.append({'iteration': i+1, 'fitness': current_fitness})
        
    return current, current_fitness, history

def stochastic_hill_climbing(initial_schedule, courses_info, rooms, timeslots, max_iter=1000):
    current = initial_schedule
    current_fitness = calculate_fitness(current, courses_info)
    history = [{'iteration': 0, 'fitness': current_fitness}]
    
    for i in range(max_iter):
        if current_fitness == 100:
            break
            
        neighbor = get_neighbor(current, rooms, timeslots)
        neighbor_fitness = calculate_fitness(neighbor, courses_info)
        
        if neighbor_fitness > current_fitness:
            current = neighbor
            current_fitness = neighbor_fitness
        elif neighbor_fitness == current_fitness:
            # Stochastic aspect: sometimes accept equal to wander plateaus
            if random.random() < 0.2:
                current = neighbor
                
        history.append({'iteration': i+1, 'fitness': current_fitness})
        
    return current, current_fitness, history

def random_restart_hill_climbing(courses_info, rooms, timeslots, num_restarts=5, max_iter=100):
    best_overall = None
    best_fitness = -9999
    overall_history = []
    
    for restart in range(num_restarts):
        # Generate random initial schedule
        initial_schedule = []
        for c_id in courses_info.keys():
            ts = random.choice(timeslots)
            initial_schedule.append({
                'course_id': c_id,
                'room_id': random.choice(rooms),
                'timeslot_id': ts['id'],
                'day': ts['day'],
                'time_idx': ts['time_idx']
            })
            
        current, c_fit, history = steepest_ascent_hill_climbing(initial_schedule, courses_info, rooms, timeslots, max_iter)
        
        # Offset iterations for history tracking
        start_idx = len(overall_history)
        for h in history:
            overall_history.append({'iteration': start_idx + h['iteration'], 'fitness': h['fitness'], 'restart': restart})
            
        if c_fit > best_fitness:
            best_fitness = c_fit
            best_overall = current
            
        if best_fitness == 100:
            break
            
    return best_overall, best_fitness, overall_history
