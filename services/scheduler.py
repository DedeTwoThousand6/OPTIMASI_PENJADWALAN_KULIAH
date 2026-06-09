import random
from database.models import db, Course, Room, Timeslot, Schedule
from algorithms.hill_climbing import simple_hill_climbing, steepest_ascent_hill_climbing, stochastic_hill_climbing, random_restart_hill_climbing
from algorithms.simulated_annealing import simulated_annealing
from algorithms.genetic_algorithm import genetic_algorithm

class SchedulerService:
    @staticmethod
    def get_data():
        courses = Course.query.all()
        rooms = Room.query.all()
        timeslots = Timeslot.query.all()
        
        courses_info = {c.id: {'lecturer_id': c.lecturer_id} for c in courses}
        room_list = [r.id for r in rooms]
        
        # map timeslots for algorithms
        time_mapping = {
            "08.00": 0, "10.00": 1, "13.00": 2, "15.00": 3, "17.00": 4, "19.00": 5
        }
        ts_list = []
        for ts in timeslots:
            ts_list.append({
                'id': ts.id,
                'day': ts.day,
                'time_idx': time_mapping.get(ts.time_start, 0)
            })
            
        return courses_info, room_list, ts_list
        
    @staticmethod
    def generate_random_initial(courses_info, room_list, ts_list):
        schedule = []
        for c_id in courses_info.keys():
            ts = random.choice(ts_list)
            schedule.append({
                'course_id': c_id,
                'room_id': random.choice(room_list),
                'timeslot_id': ts['id'],
                'day': ts['day'],
                'time_idx': ts['time_idx']
            })
        return schedule

    @staticmethod
    def run_algorithm(algo_type, **kwargs):
        courses_info, room_list, ts_list = SchedulerService.get_data()
        
        if algo_type in ['SHC', 'SAHC', 'StHC', 'SA']:
            initial = SchedulerService.generate_random_initial(courses_info, room_list, ts_list)
            
        result = None
        
        if algo_type == 'SHC':
            result = simple_hill_climbing(initial, courses_info, room_list, ts_list)
        elif algo_type == 'SAHC':
            result = steepest_ascent_hill_climbing(initial, courses_info, room_list, ts_list)
        elif algo_type == 'StHC':
            result = stochastic_hill_climbing(initial, courses_info, room_list, ts_list)
        elif algo_type == 'RRHC':
            result = random_restart_hill_climbing(courses_info, room_list, ts_list, num_restarts=5)
        elif algo_type == 'SA':
            t0 = float(kwargs.get('t0', 100.0))
            cooling_rate = float(kwargs.get('cooling_rate', 0.95))
            min_temp = float(kwargs.get('min_temp', 0.1))
            max_iter = int(kwargs.get('max_iter', 1000))
            result = simulated_annealing(initial, courses_info, room_list, ts_list, t0, cooling_rate, min_temp, max_iter)
        elif algo_type == 'GA':
            pop_size = int(kwargs.get('pop_size', 50))
            max_gen = int(kwargs.get('max_gen', 100))
            crossover_rate = float(kwargs.get('crossover_rate', 0.8))
            mutation_rate = float(kwargs.get('mutation_rate', 0.1))
            result = genetic_algorithm(courses_info, room_list, ts_list, pop_size, max_gen, crossover_rate, mutation_rate)
            
        best_schedule, best_fitness, history = result
        
        # Save to database
        Schedule.query.filter_by(algorithm=algo_type).delete() # clear old run for this algo
        for assignment in best_schedule:
            s = Schedule(
                course_id=assignment['course_id'],
                room_id=assignment['room_id'],
                timeslot_id=assignment['timeslot_id'],
                algorithm=algo_type
            )
            db.session.add(s)
        db.session.commit()
        
        return {
            'best_fitness': best_fitness,
            'history': history,
            'conflicts': 100 - best_fitness # simplistic conflict metric, could be refined
        }
