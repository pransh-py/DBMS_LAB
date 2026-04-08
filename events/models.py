from django.db import models


class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=50)
    year = models.IntegerField()

    class Meta:
        db_table = 'student'

    def __str__(self):
        return self.name


class Organizer(models.Model):
    organizer_id = models.AutoField(primary_key=True)
    organizer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'organizer'

    def __str__(self):
        return self.organizer_name


class EventCategory(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=50)

    class Meta:
        db_table = 'event_category'

    def __str__(self):
        return self.category_name


class Event(models.Model):
    event_id = models.AutoField(primary_key=True)
    event_name = models.CharField(max_length=100)
    event_date = models.DateField()
    venue = models.CharField(max_length=100)
    event_fee = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.ForeignKey(
        EventCategory, on_delete=models.SET_NULL, null=True, blank=True
    )
    organizer = models.ForeignKey(
        Organizer, on_delete=models.SET_NULL, null=True, blank=True
    )

    class Meta:
        db_table = 'event'

    def __str__(self):
        return self.event_name


class Registration(models.Model):
    registration_id = models.AutoField(primary_key=True)
    registration_date = models.DateField()
    status = models.CharField(max_length=20)
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE
    )
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE
    )

    class Meta:
        db_table = 'registration'

    def __str__(self):
        return f"REG-{self.registration_id}"


class Attendance(models.Model):
    attendance_id = models.AutoField(primary_key=True)
    attendance_status = models.CharField(max_length=10)
    registration = models.OneToOneField(
        Registration, on_delete=models.CASCADE
    )

    class Meta:
        db_table = 'attendance'

    def __str__(self):
        return f"ATT-{self.attendance_id} ({self.attendance_status})"


class Payment(models.Model):
    payment_id = models.AutoField(primary_key=True)
    payment_date = models.DateField()
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_mode = models.CharField(max_length=20)
    registration = models.OneToOneField(
        Registration, on_delete=models.CASCADE
    )

    class Meta:
        db_table = 'payment'

    def __str__(self):
        return f"PAY-{self.payment_id}"


class Certificate(models.Model):
    certificate_id = models.AutoField(primary_key=True)
    issue_date = models.DateField()
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE
    )
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE
    )

    class Meta:
        db_table = 'certificate'

    def __str__(self):
        return f"CERT-{self.certificate_id}"
