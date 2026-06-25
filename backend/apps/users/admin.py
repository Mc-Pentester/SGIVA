from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model
from .models import UserProfile, AuditLog, Direction, Service, Section

User = get_user_model()


class DirectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'created_at']
    search_fields = ['name', 'code']
    ordering = ['name']


class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'direction', 'created_at']
    list_filter = ['direction']
    search_fields = ['name', 'code']
    ordering = ['direction', 'name']


class SectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'service', 'created_at']
    list_filter = ['service']
    search_fields = ['name', 'code']
    ordering = ['service', 'name']


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'


class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = ['email', 'username', 'first_name', 'last_name', 'fonction', 'direction', 'service', 'nif', 'ninu', 'is_2fa_enabled', 'is_active']
    list_filter = ['fonction', 'direction', 'service', 'is_2fa_enabled', 'is_active', 'is_staff']
    search_fields = ['email', 'username', 'first_name', 'last_name', 'nif', 'ninu']
    ordering = ['email']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Organisation', {'fields': ('fonction', 'phone', 'nif', 'ninu', 'direction', 'service', 'section', 'is_2fa_enabled')}),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Organisation', {'fields': ('email', 'fonction', 'phone', 'nif', 'ninu', 'direction', 'service', 'section')}),
    )


class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'model_name', 'timestamp', 'ip_address']
    list_filter = ['action', 'model_name', 'timestamp']
    search_fields = ['user__email', 'description']
    readonly_fields = ['user', 'action', 'model_name', 'object_id', 'description', 
                      'ip_address', 'user_agent', 'timestamp']
    ordering = ['-timestamp']
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


# Register models
admin.site.register(Direction, DirectionAdmin)
admin.site.register(Service, ServiceAdmin)
admin.site.register(Section, SectionAdmin)
admin.site.register(User, UserAdmin)
admin.site.register(UserProfile)
admin.site.register(AuditLog, AuditLogAdmin)
