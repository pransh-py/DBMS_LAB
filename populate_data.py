import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'event_project.settings')
django.setup()

from events.models import *
from datetime import date

# Clear existing data
Certificate.objects.all().delete()
Payment.objects.all().delete()
Attendance.objects.all().delete()
Registration.objects.all().delete()
Event.objects.all().delete()
EventCategory.objects.all().delete()
Organizer.objects.all().delete()
Student.objects.all().delete()

# Students
students = [
    Student(name="Arun Kumar", email="arun.k@vit.ac.in", phone="9000000001", department="CSE", year=2),
    Student(name="Meena Lakshmi", email="meena.l@vit.ac.in", phone="9000000002", department="ECE", year=3),
    Student(name="Vikram Rao", email="vikram.r@vit.ac.in", phone="9000000003", department="CSE", year=2),
    Student(name="Sneha Iyer", email="sneha.i@vit.ac.in", phone="9000000004", department="IT", year=1),
    Student(name="Rahul Mehta", email="rahul.m@vit.ac.in", phone="9000000005", department="MECH", year=4),
    Student(name="Priya Singh", email="priya.s@vit.ac.in", phone="9000000006", department="CSE", year=3),
    Student(name="Karan Shah", email="karan.sh@vit.ac.in", phone="9000000007", department="EEE", year=2),
    Student(name="Ananya Das", email="ananya.d@vit.ac.in", phone="9000000008", department="IT", year=1),
    Student(name="Rohit Verma", email="rohit.v@vit.ac.in", phone="9000000009", department="CSE", year=3),
    Student(name="Divya Nair", email="divya.n@vit.ac.in", phone="9000000010", department="ECE", year=2),
]
Student.objects.bulk_create(students)
students = list(Student.objects.all().order_by('student_id'))

# Organizers
organizers = [
    Organizer(organizer_name="Tech Club", phone="9111111001", email="techclub@vit.ac.in"),
    Organizer(organizer_name="Cultural Committee", phone="9111111002", email="cultural@vit.ac.in"),
    Organizer(organizer_name="Sports Council", phone="9111111003", email="sports@vit.ac.in"),
    Organizer(organizer_name="IEEE Student Branch", phone="9111111004", email="ieee@vit.ac.in"),
    Organizer(organizer_name="ACM Chapter", phone="9111111005", email="acm@vit.ac.in"),
    Organizer(organizer_name="Entrepreneurship Cell", phone="9111111006", email="ecell@vit.ac.in"),
    Organizer(organizer_name="Coding Club", phone="9111111007", email="codingclub@vit.ac.in"),
    Organizer(organizer_name="Music Society", phone="9111111008", email="music@vit.ac.in"),
    Organizer(organizer_name="Drama Club", phone="9111111009", email="drama@vit.ac.in"),
    Organizer(organizer_name="Robotics Club", phone="9111111010", email="robotics@vit.ac.in"),
]
Organizer.objects.bulk_create(organizers)
organizers = list(Organizer.objects.all().order_by('organizer_id'))

# Event Categories
categories = [
    EventCategory(category_name="Technical"),
    EventCategory(category_name="Cultural"),
    EventCategory(category_name="Sports"),
    EventCategory(category_name="Workshop"),
]
EventCategory.objects.bulk_create(categories)
categories = list(EventCategory.objects.all().order_by('category_id'))

# Events
events = [
    Event(event_name="Hackathon 2026", event_date=date(2026, 3, 15), venue="Anna Auditorium", event_fee=200, category=categories[0], organizer=organizers[0]),
    Event(event_name="Cultural Fest", event_date=date(2026, 3, 20), venue="Main Ground", event_fee=0, category=categories[1], organizer=organizers[1]),
    Event(event_name="Cricket Tournament", event_date=date(2026, 3, 22), venue="Sports Complex", event_fee=150, category=categories[2], organizer=organizers[2]),
    Event(event_name="AI/ML Workshop", event_date=date(2026, 4, 1), venue="SJT Seminar Hall", event_fee=300, category=categories[3], organizer=organizers[3]),
    Event(event_name="Code Sprint", event_date=date(2026, 4, 5), venue="TT Lab 1", event_fee=100, category=categories[0], organizer=organizers[4]),
    Event(event_name="Startup Pitch", event_date=date(2026, 4, 10), venue="GDN Auditorium", event_fee=0, category=categories[3], organizer=organizers[5]),
    Event(event_name="Web Dev Bootcamp", event_date=date(2026, 4, 12), venue="TT Lab 3", event_fee=250, category=categories[3], organizer=organizers[6]),
    Event(event_name="Music Night", event_date=date(2026, 4, 15), venue="Open Air Theatre", event_fee=50, category=categories[1], organizer=organizers[7]),
    Event(event_name="Drama Festival", event_date=date(2026, 4, 18), venue="Anna Auditorium", event_fee=75, category=categories[1], organizer=organizers[8]),
    Event(event_name="Robo Wars", event_date=date(2026, 4, 20), venue="Tech Park", event_fee=500, category=categories[0], organizer=organizers[9]),
]
Event.objects.bulk_create(events)
events = list(Event.objects.all().order_by('event_id'))

# Registrations
registrations = [
    Registration(registration_date=date(2026, 3, 10), status="Confirmed", student=students[0], event=events[0]),
    Registration(registration_date=date(2026, 3, 11), status="Confirmed", student=students[1], event=events[1]),
    Registration(registration_date=date(2026, 3, 12), status="Confirmed", student=students[2], event=events[2]),
    Registration(registration_date=date(2026, 3, 13), status="Confirmed", student=students[3], event=events[3]),
    Registration(registration_date=date(2026, 3, 14), status="Confirmed", student=students[4], event=events[4]),
    Registration(registration_date=date(2026, 3, 15), status="Pending", student=students[5], event=events[5]),
    Registration(registration_date=date(2026, 3, 16), status="Confirmed", student=students[6], event=events[6]),
    Registration(registration_date=date(2026, 3, 17), status="Cancelled", student=students[7], event=events[7]),
    Registration(registration_date=date(2026, 3, 18), status="Confirmed", student=students[8], event=events[8]),
    Registration(registration_date=date(2026, 3, 19), status="Confirmed", student=students[9], event=events[9]),
]
Registration.objects.bulk_create(registrations)
registrations = list(Registration.objects.all().order_by('registration_id'))

# Attendance
attendances = [
    Attendance(attendance_status="Present", registration=registrations[0]),
    Attendance(attendance_status="Present", registration=registrations[1]),
    Attendance(attendance_status="Absent", registration=registrations[2]),
    Attendance(attendance_status="Present", registration=registrations[3]),
    Attendance(attendance_status="Present", registration=registrations[4]),
    Attendance(attendance_status="Absent", registration=registrations[5]),
    Attendance(attendance_status="Present", registration=registrations[6]),
    Attendance(attendance_status="Absent", registration=registrations[7]),
    Attendance(attendance_status="Present", registration=registrations[8]),
    Attendance(attendance_status="Present", registration=registrations[9]),
]
Attendance.objects.bulk_create(attendances)

# Payments
payments = [
    Payment(payment_date=date(2026, 3, 10), amount=200, payment_mode="Online", registration=registrations[0]),
    Payment(payment_date=date(2026, 3, 12), amount=150, payment_mode="Cash", registration=registrations[2]),
    Payment(payment_date=date(2026, 3, 13), amount=300, payment_mode="Online", registration=registrations[3]),
    Payment(payment_date=date(2026, 3, 14), amount=100, payment_mode="Online", registration=registrations[4]),
    Payment(payment_date=date(2026, 3, 16), amount=250, payment_mode="Cash", registration=registrations[6]),
    Payment(payment_date=date(2026, 3, 17), amount=50, payment_mode="Online", registration=registrations[7]),
    Payment(payment_date=date(2026, 3, 18), amount=75, payment_mode="Online", registration=registrations[8]),
    Payment(payment_date=date(2026, 3, 19), amount=500, payment_mode="Cash", registration=registrations[9]),
]
Payment.objects.bulk_create(payments)

# Certificates
certificates = [
    Certificate(issue_date=date(2026, 3, 16), student=students[0], event=events[0]),
    Certificate(issue_date=date(2026, 3, 21), student=students[1], event=events[1]),
    Certificate(issue_date=date(2026, 4, 2), student=students[3], event=events[3]),
    Certificate(issue_date=date(2026, 4, 6), student=students[4], event=events[4]),
    Certificate(issue_date=date(2026, 4, 13), student=students[6], event=events[6]),
    Certificate(issue_date=date(2026, 4, 19), student=students[8], event=events[8]),
    Certificate(issue_date=date(2026, 4, 21), student=students[9], event=events[9]),
]
Certificate.objects.bulk_create(certificates)

print("Sample data populated successfully!")
print(f"  Students: {Student.objects.count()}")
print(f"  Organizers: {Organizer.objects.count()}")
print(f"  Categories: {EventCategory.objects.count()}")
print(f"  Events: {Event.objects.count()}")
print(f"  Registrations: {Registration.objects.count()}")
print(f"  Attendance: {Attendance.objects.count()}")
print(f"  Payments: {Payment.objects.count()}")
print(f"  Certificates: {Certificate.objects.count()}")
