from django.contrib import admin
from .models import Employee, Attendance, Training, TrainingEnrollment, Evaluation, DocumentTemplate


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'user', 'position', 'department', 'contract_type', 'is_active']
    list_filter = ['department', 'contract_type', 'is_active']
    search_fields = ['employee_id', 'user__first_name', 'user__last_name', 'position']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['employee', 'date', 'check_in', 'check_out', 'status']
    list_filter = ['status', 'date']
    search_fields = ['employee__employee_id', 'employee__user__first_name']
    readonly_fields = ['created_at']


@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'end_date', 'location', 'instructor']
    list_filter = ['start_date', 'end_date']
    search_fields = ['name', 'instructor', 'location']
    readonly_fields = ['created_at']


@admin.register(TrainingEnrollment)
class TrainingEnrollmentAdmin(admin.ModelAdmin):
    list_display = ['employee', 'training', 'enrolled_at', 'completed', 'certificate_issued']
    list_filter = ['completed', 'certificate_issued']
    search_fields = ['employee__employee_id', 'training__name']
    readonly_fields = ['enrolled_at']


@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ['employee', 'evaluation_period', 'performance_score', 'evaluation_date']
    list_filter = ['evaluation_period', 'evaluation_date']
    search_fields = ['employee__employee_id', 'employee__user__first_name']
    readonly_fields = ['created_at']


@admin.register(DocumentTemplate)
class DocumentTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'document_type', 'created_at', 'updated_at']
    list_filter = ['document_type']
    search_fields = ['name']
    readonly_fields = ['created_at', 'updated_at']
