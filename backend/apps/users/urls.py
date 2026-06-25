from django.urls import path
from .views import (
    RegisterView, login_view, logout_view, UserProfileView,
    ChangePasswordView, enable_2fa, UserListView,
    DirectionListCreateView, DirectionDetailView,
    ServiceListCreateView, ServiceDetailView,
    SectionListCreateView, SectionDetailView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('enable-2fa/', enable_2fa, name='enable-2fa'),
    path('users/', UserListView.as_view(), name='user-list'),
    path('directions/', DirectionListCreateView.as_view(), name='direction-list'),
    path('directions/<int:pk>/', DirectionDetailView.as_view(), name='direction-detail'),
    path('services/', ServiceListCreateView.as_view(), name='service-list'),
    path('services/<int:pk>/', ServiceDetailView.as_view(), name='service-detail'),
    path('sections/', SectionListCreateView.as_view(), name='section-list'),
    path('sections/<int:pk>/', SectionDetailView.as_view(), name='section-detail'),
]
