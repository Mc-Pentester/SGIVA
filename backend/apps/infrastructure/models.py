from django.db import models
# from django.contrib.gis.db import models as gis_models  # Temporarily disabled for SQLite
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class InfrastructureType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)  # For map markers
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'infrastructure_types'
        verbose_name = _('Infrastructure Type')
        verbose_name_plural = _('Infrastructure Types')
    
    def __str__(self):
        return self.name


class Infrastructure(models.Model):
    STATUS_CHOICES = [
        ('operational', _('Operational')),
        ('maintenance', _('Under Maintenance')),
        ('damaged', _('Damaged')),
        ('abandoned', _('Abandoned')),
        ('construction', _('Under Construction')),
    ]
    
    PRIORITY_CHOICES = [
        ('low', _('Low')),
        ('medium', _('Medium')),
        ('high', _('High')),
        ('critical', _('Critical')),
    ]
    
    name = models.CharField(max_length=200)
    infrastructure_type = models.ForeignKey(InfrastructureType, on_delete=models.PROTECT, related_name='infrastructures')
    description = models.TextField(blank=True)
    # location = gis_models.PointField()  # Temporarily replaced for SQLite
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    address = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='operational')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    construction_date = models.DateField(null=True, blank=True)
    last_inspection_date = models.DateField(null=True, blank=True)
    responsible_department = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to='infrastructure_photos/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'infrastructures'
        verbose_name = _('Infrastructure')
        verbose_name_plural = _('Infrastructures')
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class MaintenanceRecord(models.Model):
    MAINTENANCE_TYPES = [
        ('routine', _('Routine Maintenance')),
        ('preventive', _('Preventive Maintenance')),
        ('corrective', _('Corrective Maintenance')),
        ('emergency', _('Emergency Repair')),
        ('upgrade', _('Upgrade/Improvement')),
    ]
    
    STATUS_CHOICES = [
        ('scheduled', _('Scheduled')),
        ('in_progress', _('In Progress')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
    ]
    
    infrastructure = models.ForeignKey(Infrastructure, on_delete=models.CASCADE, related_name='maintenance_records')
    maintenance_type = models.CharField(max_length=20, choices=MAINTENANCE_TYPES)
    description = models.TextField()
    scheduled_date = models.DateField()
    completed_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    performed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='maintenance_performed')
    notes = models.TextField(blank=True)
    before_photo = models.ImageField(upload_to='maintenance_photos/before/', blank=True)
    after_photo = models.ImageField(upload_to='maintenance_photos/after/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'maintenance_records'
        verbose_name = _('Maintenance Record')
        verbose_name_plural = _('Maintenance Records')
        ordering = ['-scheduled_date']
    
    def __str__(self):
        return f"{self.infrastructure.name} - {self.get_maintenance_type_display()}"


class Alert(models.Model):
    ALERT_TYPES = [
        ('damage', _('Damage Report')),
        ('malfunction', _('Malfunction')),
        ('vandalism', _('Vandalism')),
        ('blockage', _('Blockage')),
        ('leak', _('Leak')),
        ('other', _('Other')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('investigating', _('Investigating')),
        ('resolved', _('Resolved')),
        ('false_alarm', _('False Alarm')),
    ]
    
    infrastructure = models.ForeignKey(Infrastructure, on_delete=models.CASCADE, related_name='alerts')
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    description = models.TextField()
    reported_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='alerts_reported')
    reported_by_citizen = models.CharField(max_length=200, blank=True, help_text=_('Name if reported by citizen'))
    citizen_contact = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.CharField(max_length=20, choices=Infrastructure.PRIORITY_CHOICES, default='medium')
    location_description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='alert_photos/', blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    resolution_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'alerts'
        verbose_name = _('Alert')
        verbose_name_plural = _('Alerts')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.infrastructure.name} - {self.get_alert_type_display()}"


class TechnicianReport(models.Model):
    infrastructure = models.ForeignKey(Infrastructure, on_delete=models.CASCADE, related_name='technician_reports')
    technician = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='technician_reports')
    report_date = models.DateTimeField(auto_now_add=True)
    condition_assessment = models.TextField()
    immediate_actions_taken = models.TextField(blank=True)
    recommended_actions = models.TextField(blank=True)
    estimated_repair_cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    urgency_level = models.CharField(max_length=20, choices=Infrastructure.PRIORITY_CHOICES, default='medium')
    photos = models.ImageField(upload_to='technician_report_photos/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'technician_reports'
        verbose_name = _('Technician Report')
        verbose_name_plural = _('Technician Reports')
        ordering = ['-report_date']
    
    def __str__(self):
        return f"{self.infrastructure.name} - {self.report_date}"
