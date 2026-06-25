from rest_framework import generics, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Campaign, Zone, Activity, YieldData, ProductionIndicator
from .serializers import (
    CampaignSerializer, ZoneSerializer, ActivitySerializer,
    YieldDataSerializer, ProductionIndicatorSerializer
)


class CampaignListCreateView(generics.ListCreateAPIView):
    queryset = Campaign.objects.all()
    serializer_class = CampaignSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'start_date', 'end_date']
    search_fields = ['name', 'description']
    ordering = ['-start_date']


class CampaignDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Campaign.objects.all()
    serializer_class = CampaignSerializer
    permission_classes = [permissions.IsAuthenticated]


class ZoneListCreateView(generics.ListCreateAPIView):
    queryset = Zone.objects.all()
    serializer_class = ZoneSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['soil_type', 'irrigation_type']
    search_fields = ['name', 'description']


class ZoneDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Zone.objects.all()
    serializer_class = ZoneSerializer
    permission_classes = [permissions.IsAuthenticated]


class ActivityListCreateView(generics.ListCreateAPIView):
    queryset = Activity.objects.select_related('campaign', 'zone', 'assigned_to').all()
    serializer_class = ActivitySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['campaign', 'zone', 'activity_type', 'status', 'assigned_to']
    search_fields = ['description', 'notes']
    ordering = ['-scheduled_date']


class ActivityDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Activity.objects.select_related('campaign', 'zone', 'assigned_to').all()
    serializer_class = ActivitySerializer
    permission_classes = [permissions.IsAuthenticated]


class YieldDataListCreateView(generics.ListCreateAPIView):
    queryset = YieldData.objects.select_related('activity').all()
    serializer_class = YieldDataSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['activity', 'crop_type', 'harvest_date']


class YieldDataDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = YieldData.objects.select_related('activity').all()
    serializer_class = YieldDataSerializer
    permission_classes = [permissions.IsAuthenticated]


class ProductionIndicatorListCreateView(generics.ListCreateAPIView):
    queryset = ProductionIndicator.objects.select_related('campaign').all()
    serializer_class = ProductionIndicatorSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['campaign', 'measurement_date']
    search_fields = ['indicator_name']
    ordering = ['-measurement_date']


class ProductionIndicatorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProductionIndicator.objects.select_related('campaign').all()
    serializer_class = ProductionIndicatorSerializer
    permission_classes = [permissions.IsAuthenticated]
