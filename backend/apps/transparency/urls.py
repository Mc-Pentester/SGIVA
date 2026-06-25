from django.urls import path
from .views import (
    PublicReportListCreateView, PublicReportDetailView,
    ProjectListCreateView, ProjectDetailView,
    FeedbackListCreateView, FeedbackDetailView,
    ActivityLogListView,
    PerformanceMetricListCreateView, PerformanceMetricDetailView,
    public_dashboard
)

urlpatterns = [
    path('reports/', PublicReportListCreateView.as_view(), name='report-list'),
    path('reports/<int:pk>/', PublicReportDetailView.as_view(), name='report-detail'),
    path('projects/', ProjectListCreateView.as_view(), name='project-list'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),
    path('feedback/', FeedbackListCreateView.as_view(), name='feedback-list'),
    path('feedback/<int:pk>/', FeedbackDetailView.as_view(), name='feedback-detail'),
    path('activity-logs/', ActivityLogListView.as_view(), name='activity-log-list'),
    path('metrics/', PerformanceMetricListCreateView.as_view(), name='metric-list'),
    path('metrics/<int:pk>/', PerformanceMetricDetailView.as_view(), name='metric-detail'),
    path('public-dashboard/', public_dashboard, name='public-dashboard'),
]
