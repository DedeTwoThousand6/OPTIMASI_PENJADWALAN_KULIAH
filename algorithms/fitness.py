def calculate_fitness(schedule, courses_info):
    """
    Calculate the fitness score of a given schedule.
    
    schedule: list of dicts. [{'course_id': 1, 'room_id': 2, 'timeslot_id': 3, 'day': 'Senin', 'time_idx': 0}, ...]
    courses_info: dict mapping course_id to {'lecturer_id': id}
    
    Returns a fitness score. Max is 100.
    """
    fitness = 100
    
    timeslot_lecturers = {}
    timeslot_rooms = {}
    lecturer_timeslots = {}
    day_counts = {}
    
    # Initialize days
    for d in ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat']:
        day_counts[d] = 0
        
    for assignment in schedule:
        c_id = assignment['course_id']
        r_id = assignment['room_id']
        ts_id = assignment['timeslot_id']
        day = assignment['day']
        time_idx = assignment['time_idx']
        
        l_id = courses_info[c_id]['lecturer_id']
        
        # 1. Room Conflict
        if ts_id not in timeslot_rooms:
            timeslot_rooms[ts_id] = set()
        if r_id in timeslot_rooms[ts_id]:
            fitness -= 20
        else:
            timeslot_rooms[ts_id].add(r_id)
            
        # 2. Lecturer Conflict
        if ts_id not in timeslot_lecturers:
            timeslot_lecturers[ts_id] = set()
        if l_id in timeslot_lecturers[ts_id]:
            fitness -= 20
        else:
            timeslot_lecturers[ts_id].add(l_id)
            
        # 3. Empty hours tracking
        if l_id not in lecturer_timeslots:
            lecturer_timeslots[l_id] = {}
        if day not in lecturer_timeslots[l_id]:
            lecturer_timeslots[l_id][day] = []
        lecturer_timeslots[l_id][day].append(time_idx)
        
        # 4. Day distribution
        day_counts[day] += 1
        
    # Calculate empty hours penalties (-5 per empty slot)
    for l_id, days in lecturer_timeslots.items():
        for day, slots in days.items():
            slots.sort()
            for i in range(len(slots) - 1):
                diff = slots[i+1] - slots[i]
                if diff > 1:
                    fitness -= 5 * (diff - 1)
                    
    # Calculate uneven distribution penalties (-3)
    avg = len(schedule) / 5
    variance_sum = sum(abs(count - avg) for count in day_counts.values())
    if variance_sum > 5: # Arbitrary threshold indicating high variance
        fitness -= 3
        
    return fitness
