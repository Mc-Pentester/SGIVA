from django.urls import path
from .views import (
    EmployeeListCreateView, EmployeeDetailView,
    AttendanceListCreateView, AttendanceDetailView,
    TrainingListCreateView, TrainingDetailView,
    TrainingEnrollmentListCreateView, TrainingEnrollmentDetailView,
    EvaluationListCreateView, EvaluationDetailView,
    DocumentTemplateListCreateView, DocumentTemplateDetailView
)

urlpatterns = [
    path('employees/', EmployeeListCreateView.as_view(), name='employee-list'),
    path('employees/<int:pk>/', EmployeeDetailView.as_view(), name='employee-detail'),
    path('attendances/', AttendanceListCreateView.as_view(), name='attendance-list'),
    path('attendances/<int:pk>/', AttendanceDetailView.as_view(), name='attendance-detail'),
    path('trainings/', TrainingListCreateView.as_view(), name='training-list'),
    path('trainings/<int:pk>/', TrainingDetailView.as_view(), name='training-detail'),
    path('training-enrollments/', TrainingEnrollmentListCreateView.as_view(), name='enrollment-list'),
    path('training-enrollments/<int:pk>/', TrainingEnrollmentDetailView.as_view(), name='enrollment-detail'),
    path('evaluations/', EvaluationListCreateView.as_view(), name='evaluation-list'),
    path('evaluations/<int:pk>/', EvaluationDetailView.as_view(), name='evaluation-detail'),
    path('document-templates/', DocumentTemplateListCreateView.as_view(), name='template-list'),
    path('document-templates/<int:pk>/', DocumentTemplateDetailView.as_view(), name='template-detail'),
]
