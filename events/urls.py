from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # Students
    path('students/',                    views.student_list,    name='student_list'),
    path('students/add/',                views.student_add,     name='student_add'),
    path('students/<int:pk>/edit/',      views.student_edit,    name='student_edit'),
    path('students/<int:pk>/delete/',    views.student_delete,  name='student_delete'),

    # Organizers
    path('organizers/',                  views.organizer_list,    name='organizer_list'),
    path('organizers/add/',              views.organizer_add,     name='organizer_add'),
    path('organizers/<int:pk>/edit/',    views.organizer_edit,    name='organizer_edit'),
    path('organizers/<int:pk>/delete/',  views.organizer_delete,  name='organizer_delete'),

    # Event Categories
    path('categories/',                  views.category_list,    name='category_list'),
    path('categories/add/',              views.category_add,     name='category_add'),
    path('categories/<int:pk>/edit/',    views.category_edit,    name='category_edit'),
    path('categories/<int:pk>/delete/',  views.category_delete,  name='category_delete'),

    # Events
    path('events/',                      views.event_list,    name='event_list'),
    path('events/add/',                  views.event_add,     name='event_add'),
    path('events/<int:pk>/edit/',        views.event_edit,    name='event_edit'),
    path('events/<int:pk>/delete/',      views.event_delete,  name='event_delete'),

    # Registrations
    path('registrations/',                    views.registration_list,    name='registration_list'),
    path('registrations/add/',                views.registration_add,     name='registration_add'),
    path('registrations/<int:pk>/edit/',      views.registration_edit,    name='registration_edit'),
    path('registrations/<int:pk>/delete/',    views.registration_delete,  name='registration_delete'),

    # Attendance
    path('attendance/',                  views.attendance_list,    name='attendance_list'),
    path('attendance/add/',              views.attendance_add,     name='attendance_add'),
    path('attendance/<int:pk>/edit/',    views.attendance_edit,    name='attendance_edit'),
    path('attendance/<int:pk>/delete/',  views.attendance_delete,  name='attendance_delete'),

    # Payments
    path('payments/',                    views.payment_list,    name='payment_list'),
    path('payments/add/',                views.payment_add,     name='payment_add'),
    path('payments/<int:pk>/edit/',      views.payment_edit,    name='payment_edit'),
    path('payments/<int:pk>/delete/',    views.payment_delete,  name='payment_delete'),

    # Certificates
    path('certificates/',                    views.certificate_list,    name='certificate_list'),
    path('certificates/add/',                views.certificate_add,     name='certificate_add'),
    path('certificates/<int:pk>/edit/',      views.certificate_edit,    name='certificate_edit'),
    path('certificates/<int:pk>/delete/',    views.certificate_delete,  name='certificate_delete'),
]
