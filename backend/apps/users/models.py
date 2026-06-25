from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class Fonction(models.TextChoices):
    ADMIN = 'admin', _('Administrator')
    AGENT = 'agent', _('Field Agent')
    RH = 'rh', _('Human Resources')
    MODERATOR = 'moderator', _('Moderator')
    PUBLIC = 'public', _('Public User')
    TECHNICIAN = 'technician', _('Technician')
    DIRECTEUR = 'directeur', _('Director')
    CHEF_SERVICE = 'chef_service', _('Service Chief')
    CHEF_SECTION = 'chef_section', _('Section Chief')


class Direction(models.Model):
    name = models.CharField(max_length=200, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'directions'
        verbose_name = _('Direction')
        verbose_name_plural = _('Directions')
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Service(models.Model):
    direction = models.ForeignKey(Direction, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'services'
        verbose_name = _('Service')
        verbose_name_plural = _('Services')
        ordering = ['direction', 'name']
        unique_together = ['direction', 'code']
    
    def __str__(self):
        return f"{self.direction.name} - {self.name}"


class Section(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='sections')
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'sections'
        verbose_name = _('Section')
        verbose_name_plural = _('Sections')
        ordering = ['service', 'name']
        unique_together = ['service', 'code']
    
    def __str__(self):
        return f"{self.service.name} - {self.name}"


class User(AbstractUser):
    email = models.EmailField(unique=True)
    fonction = models.CharField(
        max_length=20,
        choices=Fonction.choices,
        default=Fonction.PUBLIC
    )
    phone = models.CharField(max_length=20, blank=True)
    nif = models.CharField(max_length=12, blank=True, help_text=_('NIF format: xxx-xxx-xxx-x'))
    ninu = models.CharField(max_length=10, blank=True, help_text=_('NINU format: xxxxxxxxxx'))
    direction = models.ForeignKey(Direction, on_delete=models.SET_NULL, null=True, blank=True, related_name='employees')
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True, related_name='employees')
    section = models.ForeignKey(Section, on_delete=models.SET_NULL, null=True, blank=True, related_name='employees')
    is_2fa_enabled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    
    class Meta:
        db_table = 'users'
        verbose_name = _('User')
        verbose_name_plural = _('Users')
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.email})"
    
    def has_hr_access(self):
        """Check if user has HR access (admin or RH fonction)"""
        return self.fonction in [Fonction.ADMIN, Fonction.RH]
    
    def can_view_hr_data(self):
        """Check if user can view HR data"""
        return self.has_hr_access()
    
    def can_modify_hr_data(self):
        """Check if user can modify HR data"""
        return self.has_hr_access()


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    address = models.TextField(blank=True)
    region = models.CharField(max_length=100, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True)
    bio = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=100, blank=True)
    emergency_phone = models.CharField(max_length=20, blank=True)
    
    class Meta:
        db_table = 'user_profiles'
        verbose_name = _('User Profile')
        verbose_name_plural = _('User Profiles')
    
    def __str__(self):
        return f"Profile of {self.user.email}"


class AuditLog(models.Model):
    ACTION_CHOICES = [
        ('create', _('Create')),
        ('update', _('Update')),
        ('delete', _('Delete')),
        ('view', _('View')),
        ('export', _('Export')),
        ('login', _('Login')),
        ('logout', _('Logout')),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='audit_logs')
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    model_name = models.CharField(max_length=100)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'audit_logs'
        verbose_name = _('Audit Log')
        verbose_name_plural = _('Audit Logs')
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.user} - {self.action} - {self.timestamp}"
