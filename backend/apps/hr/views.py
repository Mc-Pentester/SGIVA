from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Employee, Attendance, Training, TrainingEnrollment, Evaluation, DocumentTemplate
from .serializers import (
    EmployeeSerializer, AttendanceSerializer, TrainingSerializer,
    TrainingEnrollmentSerializer, EvaluationSerializer, DocumentTemplateSerializer
)


class EmployeeListCreateView(generics.ListCreateAPIView):
    queryset = Employee.objects.select_related('user', 'supervisor').all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['department', 'contract_type', 'is_active']
    search_fields = ['employee_id', 'user__first_name', 'user__last_name', 'position']
    ordering_fields = ['employee_id', 'hire_date', 'created_at']
    ordering = ['employee_id']
    
    def get_queryset(self):
        user = self.request.user
        # Only admin and RH can view all employees
        if user.has_hr_access():
            return Employee.objects.select_related('user', 'supervisor').all()
        # Other users can only see themselves
        return Employee.objects.filter(user=user)


class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.select_related('user', 'supervisor').all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.has_hr_access():
            return Employee.objects.select_related('user', 'supervisor').all()
        return Employee.objects.filter(user=user)


class AttendanceListCreateView(generics.ListCreateAPIView):
    queryset = Attendance.objects.select_related('employee__user').all()
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['employee', 'date', 'status']
    ordering = ['-date', 'employee']


class AttendanceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Attendance.objects.select_related('employee__user').all()
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]


class TrainingListCreateView(generics.ListCreateAPIView):
    queryset = Training.objects.all()
    serializer_class = TrainingSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['start_date', 'end_date']
    search_fields = ['name', 'instructor', 'location']
    ordering = ['-start_date']


class TrainingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Training.objects.all()
    serializer_class = TrainingSerializer
    permission_classes = [permissions.IsAuthenticated]


class TrainingEnrollmentListCreateView(generics.ListCreateAPIView):
    queryset = TrainingEnrollment.objects.select_related('employee__user', 'training').all()
    serializer_class = TrainingEnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['employee', 'training', 'completed']


class TrainingEnrollmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TrainingEnrollment.objects.select_related('employee__user', 'training').all()
    serializer_class = TrainingEnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]


class EvaluationListCreateView(generics.ListCreateAPIView):
    queryset = Evaluation.objects.select_related('employee__user', 'evaluator__user').all()
    serializer_class = EvaluationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['employee', 'evaluation_period']
    search_fields = ['employee__user__first_name', 'employee__user__last_name']
    ordering = ['-evaluation_date']


class EvaluationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Evaluation.objects.select_related('employee__user', 'evaluator__user').all()
    serializer_class = EvaluationSerializer
    permission_classes = [permissions.IsAuthenticated]


class DocumentTemplateListCreateView(generics.ListCreateAPIView):
    queryset = DocumentTemplate.objects.all()
    serializer_class = DocumentTemplateSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['document_type']


class DocumentTemplateDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = DocumentTemplate.objects.all()
    serializer_class = DocumentTemplateSerializer
    permission_classes = [permissions.IsAuthenticated]
