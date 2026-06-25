from rest_framework import generics, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import InfrastructureType, Infrastructure, MaintenanceRecord, Alert, TechnicianReport
from .serializers import (
    InfrastructureTypeSerializer, InfrastructureSerializer,
    MaintenanceRecordSerializer, AlertSerializer, TechnicianReportSerializer
)


class InfrastructureTypeListCreateView(generics.ListCreateAPIView):
    queryset = InfrastructureType.objects.all()
    serializer_class = InfrastructureTypeSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class InfrastructureTypeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InfrastructureType.objects.all()
    serializer_class = InfrastructureTypeSerializer
    permission_classes = [permissions.IsAuthenticated]


class InfrastructureListCreateView(generics.ListCreateAPIView):
    queryset = Infrastructure.objects.select_related('infrastructure_type').all()
    serializer_class = InfrastructureSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['infrastructure_type', 'status', 'priority']
    search_fields = ['name', 'description', 'address']
    ordering = ['-created_at']


class InfrastructureDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Infrastructure.objects.select_related('infrastructure_type').all()
    serializer_class = InfrastructureSerializer
    permission_classes = [permissions.IsAuthenticated]


class MaintenanceRecordListCreateView(generics.ListCreateAPIView):
    queryset = MaintenanceRecord.objects.select_related('infrastructure', 'performed_by').all()
    serializer_class = MaintenanceRecordSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['infrastructure', 'maintenance_type', 'status', 'scheduled_date']
    search_fields = ['description', 'notes']
    ordering = ['-scheduled_date']


class MaintenanceRecordDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MaintenanceRecord.objects.select_related('infrastructure', 'performed_by').all()
    serializer_class = MaintenanceRecordSerializer
    permission_classes = [permissions.IsAuthenticated]


class AlertListCreateView(generics.ListCreateAPIView):
    queryset = Alert.objects.select_related('infrastructure', 'reported_by').all()
    serializer_class = AlertSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['infrastructure', 'alert_type', 'status', 'priority']
    search_fields = ['description', 'reported_by_citizen']
    ordering = ['-created_at']


class AlertDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Alert.objects.select_related('infrastructure', 'reported_by').all()
    serializer_class = AlertSerializer
    permission_classes = [permissions.IsAuthenticated]


class TechnicianReportListCreateView(generics.ListCreateAPIView):
    queryset = TechnicianReport.objects.select_related('infrastructure', 'technician').all()
    serializer_class = TechnicianReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['infrastructure', 'technician', 'urgency_level']
    ordering = ['-report_date']


class TechnicianReportDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TechnicianReport.objects.select_related('infrastructure', 'technician').all()
    serializer_class = TechnicianReportSerializer
    permission_classes = [permissions.IsAuthenticated]
