from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import PublicReport, Project, Feedback, ActivityLog, PerformanceMetric
from .serializers import (
    PublicReportSerializer, ProjectSerializer, FeedbackSerializer,
    ActivityLogSerializer, PerformanceMetricSerializer
)


class PublicReportListCreateView(generics.ListCreateAPIView):
    queryset = PublicReport.objects.all()
    serializer_class = PublicReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['report_type', 'is_published', 'language', 'publication_date']
    search_fields = ['title', 'description']
    ordering = ['-publication_date']
    
    def get_queryset(self):
        # Public users can only see published reports
        if self.request.user.role == 'public':
            return PublicReport.objects.filter(is_published=True)
        return PublicReport.objects.all()


class PublicReportDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PublicReport.objects.all()
    serializer_class = PublicReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'public':
            return PublicReport.objects.filter(is_published=True)
        return PublicReport.objects.all()


class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'department', 'is_public', 'start_date']
    search_fields = ['name', 'description', 'responsible']
    ordering = ['-start_date']
    
    def get_queryset(self):
        if self.request.user.role == 'public':
            return Project.objects.filter(is_public=True)
        return Project.objects.all()


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'public':
            return Project.objects.filter(is_public=True)
        return Project.objects.all()


class FeedbackListCreateView(generics.ListCreateAPIView):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.AllowAny]  # Public can submit feedback
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['feedback_type', 'status', 'language']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        # Log the feedback submission
        feedback = serializer.save()
        ActivityLog.objects.create(
            action_type='feedback_received',
            description=f'Feedback received from {feedback.name}',
            entity_type='Feedback',
            entity_id=feedback.id,
            ip_address=self.get_client_ip(self.request)
        )
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class FeedbackDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def update(self, request, *args, **kwargs):
        feedback = self.get_object()
        
        # If responding to feedback, log it
        if request.data.get('response') and not feedback.response:
            request.data['responded_by'] = request.user.id
            request.data['responded_at'] = None  # Will be set on save
            
            response = super().update(request, *args, **kwargs)
            
            ActivityLog.objects.create(
                action_type='feedback_responded',
                description=f'Feedback from {feedback.name} responded by {request.user.get_full_name()}',
                entity_type='Feedback',
                entity_id=feedback.id,
                performed_by=request.user
            )
            
            return response
        
        return super().update(request, *args, **kwargs)


class ActivityLogListView(generics.ListAPIView):
    queryset = ActivityLog.objects.select_related('performed_by').all()
    serializer_class = ActivityLogSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['action_type', 'entity_type', 'timestamp']
    ordering = ['-timestamp']


class PerformanceMetricListCreateView(generics.ListCreateAPIView):
    queryset = PerformanceMetric.objects.all()
    serializer_class = PerformanceMetricSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['metric_type', 'measurement_date']
    search_fields = ['name']
    ordering = ['-measurement_date']


class PerformanceMetricDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PerformanceMetric.objects.all()
    serializer_class = PerformanceMetricSerializer
    permission_classes = [permissions.IsAuthenticated]


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def public_dashboard(request):
    """Public dashboard with summary data"""
    from apps.agriculture.models import Campaign, Activity
    from apps.infrastructure.models import Infrastructure
    from apps.users.models import User
    
    published_reports = PublicReport.objects.filter(is_published=True).count()
    active_projects = Project.objects.filter(is_public=True, status='active').count()
    completed_projects = Project.objects.filter(is_public=True, status='completed').count()
    
    # Additional stats
    active_campaigns = Campaign.objects.filter(status='active').count()
    total_activities = Activity.objects.count()
    pending_activities = Activity.objects.filter(status='pending').count()
    total_infrastructures = Infrastructure.objects.count()
    maintenance_required = Infrastructure.objects.filter(status='maintenance_required').count()
    total_users = User.objects.count()
    
    return Response({
        'published_reports': published_reports,
        'active_projects': active_projects,
        'completed_projects': completed_projects,
        'active_campaigns': active_campaigns,
        'total_activities': total_activities,
        'pending_activities': pending_activities,
        'total_infrastructures': total_infrastructures,
        'maintenance_required': maintenance_required,
        'total_users': total_users,
    })
