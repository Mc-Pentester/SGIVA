from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class Employee(models.Model):
    CONTRACT_TYPES = [
        ('cdi', _('CDI - Indefinite Contract')),
        ('cdd', _('CDD - Fixed-term Contract')),
        ('intern', _('Internship')),
        ('volunteer', _('Volunteer')),
    ]
    
    DEPARTMENTS = [
        ('admin', _('Administration')),
        ('field', _('Field Operations')),
        ('technical', _('Technical Services')),
        ('finance', _('Finance')),
        ('agriculture', _('Agriculture')),
    ]
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='employee')
    employee_id = models.CharField(max_length=20, unique=True)
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=50, choices=DEPARTMENTS)
    contract_type = models.CharField(max_length=20, choices=CONTRACT_TYPES)
    hire_date = models.DateField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    supervisor = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subordinates')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'hr_employees'
        verbose_name = _('Employee')
        verbose_name_plural = _('Employees')
        ordering = ['employee_id']
    
    def __str__(self):
        return f"{self.employee_id} - {self.user.get_full_name()}"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', _('Present')),
        ('absent', _('Absent')),
        ('late', _('Late')),
        ('leave', _('On Leave')),
    ]
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='present')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'hr_attendances'
        verbose_name = _('Attendance')
        verbose_name_plural = _('Attendances')
        unique_together = ['employee', 'date']
        ordering = ['-date', 'employee']
    
    def __str__(self):
        return f"{self.employee.employee_id} - {self.date} - {self.status}"


class Training(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    location = models.CharField(max_length=200)
    instructor = models.CharField(max_length=100)
    max_participants = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'hr_trainings'
        verbose_name = _('Training')
        verbose_name_plural = _('Trainings')
        ordering = ['-start_date']
    
    def __str__(self):
        return self.name


class TrainingEnrollment(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='training_enrollments')
    training = models.ForeignKey(Training, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)
    completion_date = models.DateField(null=True, blank=True)
    certificate_issued = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'hr_training_enrollments'
        verbose_name = _('Training Enrollment')
        verbose_name_plural = _('Training Enrollments')
        unique_together = ['employee', 'training']
    
    def __str__(self):
        return f"{self.employee.employee_id} - {self.training.name}"


class Evaluation(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='evaluations')
    evaluation_period = models.CharField(max_length=50)  # e.g., "2024 Q1"
    evaluator = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, related_name='evaluations_given')
    performance_score = models.IntegerField(help_text=_('Score out of 100'))
    strengths = models.TextField()
    areas_for_improvement = models.TextField()
    goals = models.TextField()
    comments = models.TextField(blank=True)
    evaluation_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'hr_evaluations'
        verbose_name = _('Evaluation')
        verbose_name_plural = _('Evaluations')
        ordering = ['-evaluation_date']
    
    def __str__(self):
        return f"{self.employee.employee_id} - {self.evaluation_period}"


class DocumentTemplate(models.Model):
    DOCUMENT_TYPES = [
        ('contract', _('Employment Contract')),
        ('attestation', _('Attestation')),
        ('certificate', _('Certificate')),
        ('evaluation', _('Evaluation Report')),
    ]
    
    name = models.CharField(max_length=200)
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    template_content = models.TextField()  # HTML template with placeholders
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'hr_document_templates'
        verbose_name = _('Document Template')
        verbose_name_plural = _('Document Templates')
    
    def __str__(self):
        return self.name
