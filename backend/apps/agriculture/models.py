from django.db import models
# from django.contrib.gis.db import models as gis_models  # Temporarily disabled for SQLite
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class Campaign(models.Model):
    STATUS_CHOICES = [
        ('planned', _('Planned')),
        ('active', _('Active')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
    ]
    
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    budget = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'agriculture_campaigns'
        verbose_name = _('Campaign')
        verbose_name_plural = _('Campaigns')
        ordering = ['-start_date']
    
    def __str__(self):
        return self.name


class Zone(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    area_hectares = models.DecimalField(max_digits=10, decimal_places=2)
    # geometry = gis_models.GeometryField(null=True, blank=True)  # Temporarily replaced for SQLite
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    soil_type = models.CharField(max_length=100, blank=True)
    irrigation_type = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'agriculture_zones'
        verbose_name = _('Zone')
        verbose_name_plural = _('Zones')
    
    def __str__(self):
        return self.name


class Activity(models.Model):
    ACTIVITY_TYPES = [
        ('planting', _('Planting/Seeding')),
        ('harvest', _('Harvest')),
        ('irrigation', _('Irrigation')),
        ('fertilization', _('Fertilization')),
        ('pest_control', _('Pest Control')),
        ('maintenance', _('Maintenance')),
        ('cleaning', _('Cleaning/Curage')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('in_progress', _('In Progress')),
        ('completed', _('Completed')),
        ('delayed', _('Delayed')),
    ]
    
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='activities')
    zone = models.ForeignKey(Zone, on_delete=models.SET_NULL, null=True, related_name='activities')
    activity_type = models.CharField(max_length=50, choices=ACTIVITY_TYPES)
    description = models.TextField()
    scheduled_date = models.DateField()
    completed_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_activities')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'agriculture_activities'
        verbose_name = _('Activity')
        verbose_name_plural = _('Activities')
        ordering = ['-scheduled_date']
    
    def __str__(self):
        return f"{self.get_activity_type_display()} - {self.campaign.name}"


class YieldData(models.Model):
    activity = models.OneToOneField(Activity, on_delete=models.CASCADE, related_name='yield_data')
    crop_type = models.CharField(max_length=100)
    quantity_tons = models.DecimalField(max_digits=10, decimal_places=2)
    quality_grade = models.CharField(max_length=50, blank=True)
    harvest_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'agriculture_yield_data'
        verbose_name = _('Yield Data')
        verbose_name_plural = _('Yield Data')
    
    def __str__(self):
        return f"{self.crop_type} - {self.quantity_tons} tons"


class ProductionIndicator(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='indicators')
    indicator_name = models.CharField(max_length=200)
    target_value = models.DecimalField(max_digits=10, decimal_places=2)
    actual_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    unit = models.CharField(max_length=50)  # e.g., 'tons', 'hectares', '%'
    measurement_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'agriculture_indicators'
        verbose_name = _('Production Indicator')
        verbose_name_plural = _('Production Indicators')
        ordering = ['-measurement_date']
    
    def __str__(self):
        return f"{self.indicator_name} - {self.campaign.name}"
    
    @property
    def achievement_percentage(self):
        if self.target_value and self.actual_value:
            return (self.actual_value / self.target_value) * 100
        return None
