from django import forms
from .models import (
    Student, Organizer, EventCategory, Event,
    Registration, Attendance, Payment, Certificate
)


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone', 'department', 'year']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Rahul Kumar'}),
            'email': forms.EmailInput(attrs={'placeholder': 'e.g. rahul@email.com'}),
            'phone': forms.TextInput(attrs={'placeholder': 'e.g. 9876543210'}),
            'department': forms.TextInput(attrs={'placeholder': 'e.g. CSE'}),
            'year': forms.NumberInput(attrs={'placeholder': 'e.g. 2', 'min': 1, 'max': 5}),
        }


class OrganizerForm(forms.ModelForm):
    class Meta:
        model = Organizer
        fields = ['organizer_name', 'phone', 'email']
        widgets = {
            'organizer_name': forms.TextInput(attrs={'placeholder': 'e.g. Tech Club'}),
            'phone': forms.TextInput(attrs={'placeholder': 'e.g. 9876543210'}),
            'email': forms.EmailInput(attrs={'placeholder': 'e.g. techclub@vit.ac.in'}),
        }


class EventCategoryForm(forms.ModelForm):
    class Meta:
        model = EventCategory
        fields = ['category_name']
        widgets = {
            'category_name': forms.TextInput(attrs={'placeholder': 'e.g. Technical'}),
        }


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['event_name', 'event_date', 'venue', 'event_fee', 'category', 'organizer']
        widgets = {
            'event_name': forms.TextInput(attrs={'placeholder': 'e.g. Hackathon 2026'}),
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'venue': forms.TextInput(attrs={'placeholder': 'e.g. Anna Auditorium'}),
            'event_fee': forms.NumberInput(attrs={'placeholder': 'e.g. 200.00', 'step': '0.01'}),
        }


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['registration_date', 'status', 'student', 'event']
        widgets = {
            'registration_date': forms.DateInput(attrs={'type': 'date'}),
            'status': forms.Select(choices=[
                ('Confirmed', 'Confirmed'),
                ('Pending', 'Pending'),
                ('Cancelled', 'Cancelled'),
            ]),
        }


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['attendance_status', 'registration']
        widgets = {
            'attendance_status': forms.Select(choices=[
                ('Present', 'Present'),
                ('Absent', 'Absent'),
            ]),
        }


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_date', 'amount', 'payment_mode', 'registration']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'amount': forms.NumberInput(attrs={'placeholder': 'e.g. 200.00', 'step': '0.01'}),
            'payment_mode': forms.Select(choices=[
                ('Online', 'Online'),
                ('Cash', 'Cash'),
            ]),
        }


class CertificateForm(forms.ModelForm):
    class Meta:
        model = Certificate
        fields = ['issue_date', 'student', 'event']
        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
        }
