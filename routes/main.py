from flask import Blueprint, render_template
from database.models import Lecturer, Course, Room, Timeslot

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def dashboard():
    stats = {
        'lecturers': Lecturer.query.count(),
        'courses': Course.query.count(),
        'rooms': Room.query.count(),
        'timeslots': Timeslot.query.count()
    }
    return render_template('dashboard.html', stats=stats)

@main_bp.route('/hc')
def hill_climbing():
    return render_template('hill_climbing.html')

@main_bp.route('/sa')
def simulated_annealing():
    return render_template('simulated_annealing.html')

@main_bp.route('/ga')
def genetic_algorithm():
    return render_template('genetic_algorithm.html')

@main_bp.route('/compare')
def comparison():
    return render_template('comparison.html')

@main_bp.route('/about')
def about():
    return render_template('about.html')
