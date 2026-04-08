from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Sum
from .models import (
    Student, Organizer, EventCategory, Event,
    Registration, Attendance, Payment, Certificate
)
from .forms import (
    StudentForm, OrganizerForm, EventCategoryForm, EventForm,
    RegistrationForm, AttendanceForm, PaymentForm, CertificateForm
)


# ── DASHBOARD ──────────────────────────────────────────────────────────────
def dashboard(request):
    total_revenue = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
    return render(request, 'events/dashboard.html', {
        'student_count': Student.objects.count(),
        'event_count': Event.objects.count(),
        'category_count': EventCategory.objects.count(),
        'organizer_count': Organizer.objects.count(),
        'registration_count': Registration.objects.count(),
        'attendance_count': Attendance.objects.count(),
        'payment_count': Payment.objects.count(),
        'certificate_count': Certificate.objects.count(),
        'confirmed_count': Registration.objects.filter(status='Confirmed').count(),
        'pending_count': Registration.objects.filter(status='Pending').count(),
        'cancelled_count': Registration.objects.filter(status='Cancelled').count(),
        'present_count': Attendance.objects.filter(attendance_status='Present').count(),
        'absent_count': Attendance.objects.filter(attendance_status='Absent').count(),
        'total_revenue': total_revenue,
        'recent_events': Event.objects.select_related('category', 'organizer').order_by('-event_id')[:5],
        'recent_registrations': Registration.objects.select_related('student', 'event').order_by('-registration_id')[:5],
    })


# ── STUDENTS ───────────────────────────────────────────────────────────────
def student_list(request):
    students = Student.objects.all().order_by('student_id')
    rows = [{'pk': s.pk, 'cells': [s.student_id, s.name, s.email, s.phone, s.department, s.year]}
            for s in students]
    return render(request, 'events/list.html', {
        'title': 'Students', 'icon': 'S', 'headers': ['ID', 'Name', 'Email', 'Phone', 'Dept', 'Year'],
        'rows': rows, 'add_url_name': 'student_add',
        'edit_url_name': 'student_edit', 'delete_url_name': 'student_delete',
    })


def student_add(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully.')
        return redirect('student_list')
    return render(request, 'events/form.html', {
        'title': 'Add Student', 'form': form, 'back_url_name': 'student_list',
    })


def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student updated successfully.')
        return redirect('student_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Student', 'form': form, 'back_url_name': 'student_list',
    })


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted.')
        return redirect('student_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Student', 'object_name': str(student),
        'back_url_name': 'student_list',
    })


# ── ORGANIZERS ─────────────────────────────────────────────────────────────
def organizer_list(request):
    organizers = Organizer.objects.all().order_by('organizer_id')
    rows = [{'pk': o.pk, 'cells': [o.organizer_id, o.organizer_name, o.phone or '-', o.email or '-']}
            for o in organizers]
    return render(request, 'events/list.html', {
        'title': 'Organizers', 'icon': 'O', 'headers': ['ID', 'Name', 'Phone', 'Email'],
        'rows': rows, 'add_url_name': 'organizer_add',
        'edit_url_name': 'organizer_edit', 'delete_url_name': 'organizer_delete',
    })


def organizer_add(request):
    form = OrganizerForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Organizer added successfully.')
        return redirect('organizer_list')
    return render(request, 'events/form.html', {
        'title': 'Add Organizer', 'form': form, 'back_url_name': 'organizer_list',
    })


def organizer_edit(request, pk):
    organizer = get_object_or_404(Organizer, pk=pk)
    form = OrganizerForm(request.POST or None, instance=organizer)
    if form.is_valid():
        form.save()
        messages.success(request, 'Organizer updated successfully.')
        return redirect('organizer_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Organizer', 'form': form, 'back_url_name': 'organizer_list',
    })


def organizer_delete(request, pk):
    organizer = get_object_or_404(Organizer, pk=pk)
    if request.method == 'POST':
        organizer.delete()
        messages.success(request, 'Organizer deleted.')
        return redirect('organizer_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Organizer', 'object_name': str(organizer),
        'back_url_name': 'organizer_list',
    })


# ── EVENT CATEGORIES ───────────────────────────────────────────────────────
def category_list(request):
    categories = EventCategory.objects.all().order_by('category_id')
    rows = [{'pk': c.pk, 'cells': [c.category_id, c.category_name]}
            for c in categories]
    return render(request, 'events/list.html', {
        'title': 'Event Categories', 'icon': 'C', 'headers': ['ID', 'Category Name'],
        'rows': rows, 'add_url_name': 'category_add',
        'edit_url_name': 'category_edit', 'delete_url_name': 'category_delete',
    })


def category_add(request):
    form = EventCategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Category added successfully.')
        return redirect('category_list')
    return render(request, 'events/form.html', {
        'title': 'Add Category', 'form': form, 'back_url_name': 'category_list',
    })


def category_edit(request, pk):
    category = get_object_or_404(EventCategory, pk=pk)
    form = EventCategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        messages.success(request, 'Category updated successfully.')
        return redirect('category_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Category', 'form': form, 'back_url_name': 'category_list',
    })


def category_delete(request, pk):
    category = get_object_or_404(EventCategory, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted.')
        return redirect('category_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Category', 'object_name': str(category),
        'back_url_name': 'category_list',
    })


# ── EVENTS ─────────────────────────────────────────────────────────────────
def event_list(request):
    events = Event.objects.select_related('category', 'organizer').all().order_by('event_id')
    rows = [
        {'pk': e.pk, 'cells': [
            e.event_id, e.event_name, str(e.event_date),
            e.venue, f"{e.event_fee}",
            str(e.category) if e.category else '-',
            str(e.organizer) if e.organizer else '-',
        ]}
        for e in events
    ]
    return render(request, 'events/list.html', {
        'title': 'Events', 'icon': 'E',
        'headers': ['ID', 'Name', 'Date', 'Venue', 'Fee', 'Category', 'Organizer'],
        'rows': rows, 'add_url_name': 'event_add',
        'edit_url_name': 'event_edit', 'delete_url_name': 'event_delete',
    })


def event_add(request):
    form = EventForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Event added successfully.')
        return redirect('event_list')
    return render(request, 'events/form.html', {
        'title': 'Add Event', 'form': form, 'back_url_name': 'event_list',
    })


def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    form = EventForm(request.POST or None, instance=event)
    if form.is_valid():
        form.save()
        messages.success(request, 'Event updated successfully.')
        return redirect('event_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Event', 'form': form, 'back_url_name': 'event_list',
    })


def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted.')
        return redirect('event_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Event', 'object_name': str(event),
        'back_url_name': 'event_list',
    })


# ── REGISTRATIONS ──────────────────────────────────────────────────────────
def registration_list(request):
    registrations = Registration.objects.select_related('student', 'event').all().order_by('registration_id')
    rows = [
        {'pk': r.pk, 'cells': [
            r.registration_id, str(r.registration_date), r.status,
            str(r.student) if r.student else '-',
            str(r.event) if r.event else '-',
        ]}
        for r in registrations
    ]
    return render(request, 'events/list.html', {
        'title': 'Registrations', 'icon': 'R',
        'headers': ['ID', 'Date', 'Status', 'Student', 'Event'],
        'rows': rows, 'add_url_name': 'registration_add',
        'edit_url_name': 'registration_edit', 'delete_url_name': 'registration_delete',
    })


def registration_add(request):
    form = RegistrationForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Registration added successfully.')
        return redirect('registration_list')
    return render(request, 'events/form.html', {
        'title': 'Add Registration', 'form': form, 'back_url_name': 'registration_list',
    })


def registration_edit(request, pk):
    registration = get_object_or_404(Registration, pk=pk)
    form = RegistrationForm(request.POST or None, instance=registration)
    if form.is_valid():
        form.save()
        messages.success(request, 'Registration updated successfully.')
        return redirect('registration_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Registration', 'form': form, 'back_url_name': 'registration_list',
    })


def registration_delete(request, pk):
    registration = get_object_or_404(Registration, pk=pk)
    if request.method == 'POST':
        registration.delete()
        messages.success(request, 'Registration deleted.')
        return redirect('registration_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Registration', 'object_name': str(registration),
        'back_url_name': 'registration_list',
    })


# ── ATTENDANCE ─────────────────────────────────────────────────────────────
def attendance_list(request):
    attendances = Attendance.objects.select_related('registration', 'registration__student', 'registration__event').all().order_by('attendance_id')
    rows = [
        {'pk': a.pk, 'cells': [
            a.attendance_id, a.attendance_status,
            str(a.registration),
            str(a.registration.student) if a.registration else '-',
            str(a.registration.event) if a.registration else '-',
        ]}
        for a in attendances
    ]
    return render(request, 'events/list.html', {
        'title': 'Attendance', 'icon': 'A',
        'headers': ['ID', 'Status', 'Registration', 'Student', 'Event'],
        'rows': rows, 'add_url_name': 'attendance_add',
        'edit_url_name': 'attendance_edit', 'delete_url_name': 'attendance_delete',
    })


def attendance_add(request):
    form = AttendanceForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Attendance recorded successfully.')
        return redirect('attendance_list')
    return render(request, 'events/form.html', {
        'title': 'Mark Attendance', 'form': form, 'back_url_name': 'attendance_list',
    })


def attendance_edit(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    form = AttendanceForm(request.POST or None, instance=attendance)
    if form.is_valid():
        form.save()
        messages.success(request, 'Attendance updated successfully.')
        return redirect('attendance_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Attendance', 'form': form, 'back_url_name': 'attendance_list',
    })


def attendance_delete(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        attendance.delete()
        messages.success(request, 'Attendance deleted.')
        return redirect('attendance_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Attendance', 'object_name': str(attendance),
        'back_url_name': 'attendance_list',
    })


# ── PAYMENTS ───────────────────────────────────────────────────────────────
def payment_list(request):
    payments = Payment.objects.select_related('registration', 'registration__student', 'registration__event').all().order_by('payment_id')
    rows = [
        {'pk': p.pk, 'cells': [
            p.payment_id, str(p.payment_date), f"{p.amount}",
            p.payment_mode, str(p.registration),
        ]}
        for p in payments
    ]
    return render(request, 'events/list.html', {
        'title': 'Payments', 'icon': 'P',
        'headers': ['ID', 'Date', 'Amount', 'Mode', 'Registration'],
        'rows': rows, 'add_url_name': 'payment_add',
        'edit_url_name': 'payment_edit', 'delete_url_name': 'payment_delete',
    })


def payment_add(request):
    form = PaymentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Payment recorded successfully.')
        return redirect('payment_list')
    return render(request, 'events/form.html', {
        'title': 'Add Payment', 'form': form, 'back_url_name': 'payment_list',
    })


def payment_edit(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    form = PaymentForm(request.POST or None, instance=payment)
    if form.is_valid():
        form.save()
        messages.success(request, 'Payment updated successfully.')
        return redirect('payment_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Payment', 'form': form, 'back_url_name': 'payment_list',
    })


def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        messages.success(request, 'Payment deleted.')
        return redirect('payment_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Payment', 'object_name': str(payment),
        'back_url_name': 'payment_list',
    })


# ── CERTIFICATES ───────────────────────────────────────────────────────────
def certificate_list(request):
    certificates = Certificate.objects.select_related('student', 'event').all().order_by('certificate_id')
    rows = [
        {'pk': c.pk, 'cells': [
            c.certificate_id, str(c.issue_date),
            str(c.student) if c.student else '-',
            str(c.event) if c.event else '-',
        ]}
        for c in certificates
    ]
    return render(request, 'events/list.html', {
        'title': 'Certificates', 'icon': 'T',
        'headers': ['ID', 'Issue Date', 'Student', 'Event'],
        'rows': rows, 'add_url_name': 'certificate_add',
        'edit_url_name': 'certificate_edit', 'delete_url_name': 'certificate_delete',
    })


def certificate_add(request):
    form = CertificateForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Certificate issued successfully.')
        return redirect('certificate_list')
    return render(request, 'events/form.html', {
        'title': 'Issue Certificate', 'form': form, 'back_url_name': 'certificate_list',
    })


def certificate_edit(request, pk):
    certificate = get_object_or_404(Certificate, pk=pk)
    form = CertificateForm(request.POST or None, instance=certificate)
    if form.is_valid():
        form.save()
        messages.success(request, 'Certificate updated successfully.')
        return redirect('certificate_list')
    return render(request, 'events/form.html', {
        'title': 'Edit Certificate', 'form': form, 'back_url_name': 'certificate_list',
    })


def certificate_delete(request, pk):
    certificate = get_object_or_404(Certificate, pk=pk)
    if request.method == 'POST':
        certificate.delete()
        messages.success(request, 'Certificate deleted.')
        return redirect('certificate_list')
    return render(request, 'events/confirm_delete.html', {
        'title': 'Delete Certificate', 'object_name': str(certificate),
        'back_url_name': 'certificate_list',
    })
