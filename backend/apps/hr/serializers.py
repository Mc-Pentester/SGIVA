from rest_framework import serializers
from .models import Employee, Attendance, Training, TrainingEnrollment, Evaluation, DocumentTemplate


class EmployeeSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    supervisor_name = serializers.CharField(source='supervisor.user.get_full_name', read_only=True)
    
    class Meta:
        model = Employee
        fields = ['id', 'employee_id', 'user', 'user_email', 'user_full_name', 
                  'position', 'department', 'contract_type', 'hire_date', 
                  'salary', 'supervisor', 'supervisor_name', 'is_active', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class AttendanceSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.user.get_full_name', read_only=True)
    employee_id = serializers.CharField(source='employee.employee_id', read_only=True)
    
    class Meta:
        model = Attendance
        fields = ['id', 'employee', 'employee_name', 'employee_id', 'date', 
                  'check_in', 'check_out', 'status', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']


class TrainingSerializer(serializers.ModelSerializer):
    enrolled_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Training
        fields = ['id', 'name', 'description', 'start_date', 'end_date', 
                  'location', 'instructor', 'max_participants', 'enrolled_count', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_enrolled_count(self, obj):
        return obj.enrollments.count()


class TrainingEnrollmentSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.user.get_full_name', read_only=True)
    training_name = serializers.CharField(source='training.name', read_only=True)
    
    class Meta:
        model = TrainingEnrollment
        fields = ['id', 'employee', 'employee_name', 'training', 'training_name', 
                  'enrolled_at', 'completed', 'completion_date', 'certificate_issued']
        read_only_fields = ['id', 'enrolled_at']


class EvaluationSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.user.get_full_name', read_only=True)
    evaluator_name = serializers.CharField(source='evaluator.user.get_full_name', read_only=True)
    
    class Meta:
        model = Evaluation
        fields = ['id', 'employee', 'employee_name', 'evaluation_period', 
                  'evaluator', 'evaluator_name', 'performance_score', 
                  'strengths', 'areas_for_improvement', 'goals', 'comments', 
                  'evaluation_date', 'created_at']
        read_only_fields = ['id', 'created_at']


class DocumentTemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentTemplate
        fields = ['id', 'name', 'document_type', 'template_content', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
