from database.models import db, Lecturer, Course, Room, Timeslot
import random

def seed_data():
    # Check if we already seeded
    if Lecturer.query.first():
        print("Database already seeded.")
        return

    print("Seeding database...")

    # 10 Lecturers
    lecturer_names = [
        "Dr. Budi Santoso", "Prof. Andi Wijaya", "Dr. Siti Aminah", "Ir. Rudi Hartono",
        "Dr. Rina Wati", "Prof. Joko Susilo", "Dr. Eka Putra", "Ir. Maya Sari",
        "Dr. Surya Dharma", "Prof. Lina Marlina"
    ]
    lecturers = []
    for name in lecturer_names:
        l = Lecturer(name=name)
        db.session.add(l)
        lecturers.append(l)
    db.session.commit()

    # 20 Courses
    course_names = [
        "Kecerdasan Buatan", "Struktur Data", "Algoritma Pemrograman", "Basis Data",
        "Jaringan Komputer", "Sistem Operasi", "Rekayasa Perangkat Lunak", "Interaksi Manusia dan Komputer",
        "Matematika Diskrit", "Kalkulus", "Fisika Dasar", "Pemrograman Web",
        "Pemrograman Mobile", "Keamanan Siber", "Machine Learning", "Data Mining",
        "Komputasi Awan", "Internet of Things", "Sistem Pakar", "Logika Informatika"
    ]
    
    for i, name in enumerate(course_names):
        # Assign lecturer randomly
        lecturer = lecturers[i % len(lecturers)] 
        c = Course(name=name, credit_hours=2, lecturer_id=lecturer.id)
        db.session.add(c)
    db.session.commit()

    # 8 Rooms
    room_names = ["Ruang A101", "Ruang A102", "Ruang A103", "Ruang A104", 
                  "Ruang B201", "Ruang B202", "Ruang B203", "Ruang B204"]
    for name in room_names:
        r = Room(name=name, capacity=40)
        db.session.add(r)
    db.session.commit()

    # 5 Days, 6 Slots = 30 Timeslots
    days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
    slots = [
        ("08.00", "10.00"),
        ("10.00", "12.00"),
        ("13.00", "15.00"),
        ("15.00", "17.00"),
        ("17.00", "19.00"),
        ("19.00", "21.00")
    ]
    
    for day in days:
        for start, end in slots:
            ts = Timeslot(day=day, time_start=start, time_end=end)
            db.session.add(ts)
    
    db.session.commit()
    print("Seeding completed successfully.")
