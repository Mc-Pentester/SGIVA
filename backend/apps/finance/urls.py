from django.urls import path
from .views import (
    BudgetListCreateView, BudgetDetailView,
    ExpenseListCreateView, ExpenseDetailView,
    DeliveryListCreateView, DeliveryDetailView,
    FinancialReportListCreateView, FinancialReportDetailView,
    BudgetAllocationListCreateView, BudgetAllocationDetailView
)

urlpatterns = [
    path('budgets/', BudgetListCreateView.as_view(), name='budget-list'),
    path('budgets/<int:pk>/', BudgetDetailView.as_view(), name='budget-detail'),
    path('expenses/', ExpenseListCreateView.as_view(), name='expense-list'),
    path('expenses/<int:pk>/', ExpenseDetailView.as_view(), name='expense-detail'),
    path('deliveries/', DeliveryListCreateView.as_view(), name='delivery-list'),
    path('deliveries/<int:pk>/', DeliveryDetailView.as_view(), name='delivery-detail'),
    path('reports/', FinancialReportListCreateView.as_view(), name='report-list'),
    path('reports/<int:pk>/', FinancialReportDetailView.as_view(), name='report-detail'),
    path('budget-allocations/', BudgetAllocationListCreateView.as_view(), name='allocation-list'),
    path('budget-allocations/<int:pk>/', BudgetAllocationDetailView.as_view(), name='allocation-detail'),
]
