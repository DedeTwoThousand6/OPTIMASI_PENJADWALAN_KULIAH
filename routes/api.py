from flask import Blueprint, jsonify, request
from services.scheduler import SchedulerService
from database.models import Schedule, Course, Room, Timeslot, Lecturer

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/run', methods=['POST'])
def run_algorithm():
    data = request.json
    algo_type = data.get('algorithm')
    
    if not algo_type:
        return jsonify({'error': 'Algorithm type is required'}), 400
        
    try:
        result = SchedulerService.run_algorithm(algo_type, **data)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/schedule/<algo_type>', methods=['GET'])
def get_schedule(algo_type):
    schedules = Schedule.query.filter_by(algorithm=algo_type).all()
    
    if not schedules:
        return jsonify([])
        
    result = []
    for s in schedules:
        result.append({
            'course': s.course.name,
            'lecturer': s.course.lecturer.name,
            'room': s.room.name,
            'day': s.timeslot.day,
            'time': f"{s.timeslot.time_start}-{s.timeslot.time_end}"
        })
        
    return jsonify(result)
