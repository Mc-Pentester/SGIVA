from django.urls import path
from .views import (
    InfrastructureTypeListCreateView, InfrastructureTypeDetailView,
    InfrastructureListCreateView, InfrastructureDetailView,
    MaintenanceRecordListCreateView, MaintenanceRecordDetailView,
    AlertListCreateView, AlertDetailView,
    TechnicianReportListCreateView, TechnicianReportDetailView
)

urlpatterns = [
    path('types/', InfrastructureTypeListCreateView.as_view(), name='infrastructure-type-list'),
    path('types/<int:pk>/', InfrastructureTypeDetailView.as_view(), name='infrastructure-type-detail'),
    path('infrastructures/', InfrastructureListCreateView.as_view(), name='infrastructure-list'),
    path('infrastructures/<int:pk>/', InfrastructureDetailView.as_view(), name='infrastructure-detail'),
    path('maintenance/', MaintenanceRecordListCreateView.as_view(), name='maintenance-list'),
    path('maintenance/<int:pk>/', MaintenanceRecordDetailView.as_view(), name='maintenance-detail'),
    path('alerts/', AlertListCreateView.as_view(), name='alert-list'),
    path('alerts/<int:pk>/', AlertDetailView.as_view(), name='alert-detail'),
    path('technician-reports/', TechnicianReportListCreateView.as_view(), name='technician-report-list'),
    path('technician-reports/<int:pk>/', TechnicianReportDetailView.as_view(), name='technician-report-detail'),
]
