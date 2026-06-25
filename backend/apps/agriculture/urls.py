from django.urls import path
from .views import (
    CampaignListCreateView, CampaignDetailView,
    ZoneListCreateView, ZoneDetailView,
    ActivityListCreateView, ActivityDetailView,
    YieldDataListCreateView, YieldDataDetailView,
    ProductionIndicatorListCreateView, ProductionIndicatorDetailView
)

urlpatterns = [
    path('campaigns/', CampaignListCreateView.as_view(), name='campaign-list'),
    path('campaigns/<int:pk>/', CampaignDetailView.as_view(), name='campaign-detail'),
    path('zones/', ZoneListCreateView.as_view(), name='zone-list'),
    path('zones/<int:pk>/', ZoneDetailView.as_view(), name='zone-detail'),
    path('activities/', ActivityListCreateView.as_view(), name='activity-list'),
    path('activities/<int:pk>/', ActivityDetailView.as_view(), name='activity-detail'),
    path('yield-data/', YieldDataListCreateView.as_view(), name='yield-list'),
    path('yield-data/<int:pk>/', YieldDataDetailView.as_view(), name='yield-detail'),
    path('indicators/', ProductionIndicatorListCreateView.as_view(), name='indicator-list'),
    path('indicators/<int:pk>/', ProductionIndicatorDetailView.as_view(), name='indicator-detail'),
]
