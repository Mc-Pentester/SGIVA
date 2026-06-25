from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class PublicReport(models.Model):
    REPORT_TYPES = [
        ('annual', _('Annual Report')),
        ('quarterly', _('Quarterly Report')),
        ('monthly', _('Monthly Report')),
        ('project', _('Project Report')),
        ('financial', _('Financial Report')),
        ('audit', _('Audit Report')),
    ]
    
    title = models.CharField(max_length=300)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    description = models.TextField()
    publication_date = models.DateField()
    file = models.FileField(upload_to='public_reports/')
    file_size = models.PositiveIntegerField(editable=False, null=True, blank=True)
    download_count = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    language = models.CharField(max_length=10, default='fr')  # fr, ht, en
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'transparency_reports'
        verbose_name = _('Public Report')
        verbose_name_plural = _('Public Reports')
        ordering = ['-publication_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if self.file:
            self.file_size = self.file.size
        super().save(*args, **kwargs)


class Project(models.Model):
    STATUS_CHOICES = [
        ('planning', _('Planning')),
        ('active', _('Active')),
        ('on_hold', _('On Hold')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
    ]
    
    name = models.CharField(max_length=300)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning')
    budget = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    spent_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    responsible = models.CharField(max_length=200)
    department = models.CharField(max_length=100, blank=True)
    progress_percentage = models.PositiveIntegerField(default=0, help_text=_('Progress percentage (0-100)'))
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'transparency_projects'
        verbose_name = _('Project')
        verbose_name_plural = _('Projects')
        ordering = ['-start_date']
    
    def __str__(self):
        return self.name
    
    @property
    def remaining_budget(self):
        if self.budget:
            return self.budget - self.spent_amount
        return None


class Feedback(models.Model):
    FEEDBACK_TYPES = [
        ('suggestion', _('Suggestion')),
        ('complaint', _('Complaint')),
        ('question', _('Question')),
        ('appreciation', _('Appreciation')),
        ('report', _('Report Issue')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('reviewed', _('Reviewed')),
        ('responded', _('Responded')),
        ('resolved', _('Resolved')),
        ('dismissed', _('Dismissed')),
    ]
    
    feedback_type = models.CharField(max_length=20, choices=FEEDBACK_TYPES)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    language = models.CharField(max_length=10, default='fr')  # fr, ht, en
    attachment = models.FileField(upload_to='feedback_attachments/', blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    response = models.TextField(blank=True)
    responded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='feedback_responses')
    responded_at = models.DateTimeField(null=True, blank=True)
    is_public = models.BooleanField(default=False)  # Whether to display publicly
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'transparency_feedback'
        verbose_name = _('Feedback')
        verbose_name_plural = _('Feedback')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.get_feedback_type_display()}"


class ActivityLog(models.Model):
    ACTION_TYPES = [
        ('report_published', _('Report Published')),
        ('project_updated', _('Project Updated')),
        ('feedback_received', _('Feedback Received')),
        ('feedback_responded', _('Feedback Responded')),
        ('data_updated', _('Data Updated')),
    ]
    
    action_type = models.CharField(max_length=30, choices=ACTION_TYPES)
    description = models.TextField()
    entity_type = models.CharField(max_length=50)  # e.g., 'Report', 'Project', 'Feedback'
    entity_id = models.PositiveIntegerField(null=True, blank=True)
    performed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='activity_logs')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'transparency_activity_logs'
        verbose_name = _('Activity Log')
        verbose_name_plural = _('Activity Logs')
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.get_action_type_display()} - {self.timestamp}"


class PerformanceMetric(models.Model):
    METRIC_TYPES = [
        ('budget_utilization', _('Budget Utilization')),
        ('project_completion', _('Project Completion')),
        ('infrastructure_maintenance', _('Infrastructure Maintenance')),
        ('agricultural_yield', _('Agricultural Yield')),
        ('community_satisfaction', _('Community Satisfaction')),
    ]
    
    metric_type = models.CharField(max_length=50, choices=METRIC_TYPES)
    name = models.CharField(max_length=200)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    target = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=50)  # e.g., '%', 'tons', 'HTG'
    measurement_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'transparency_metrics'
        verbose_name = _('Performance Metric')
        verbose_name_plural = _('Performance Metrics')
        ordering = ['-measurement_date']
    
    def __str__(self):
        return f"{self.name} - {self.value} {self.unit}"
    
    @property
    def achievement_percentage(self):
        if self.target and self.target != 0:
            return (self.value / self.target) * 100
        return None
