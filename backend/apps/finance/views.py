from rest_framework import generics, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Budget, Expense, Delivery, FinancialReport, BudgetAllocation
from .serializers import (
    BudgetSerializer, ExpenseSerializer, DeliverySerializer,
    FinancialReportSerializer, BudgetAllocationSerializer
)


class BudgetListCreateView(generics.ListCreateAPIView):
    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['fiscal_year']
    search_fields = ['name', 'description']
    ordering = ['-fiscal_year', 'name']


class BudgetDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer
    permission_classes = [permissions.IsAuthenticated]


class ExpenseListCreateView(generics.ListCreateAPIView):
    queryset = Expense.objects.select_related('budget', 'requested_by', 'approved_by').all()
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['budget', 'category', 'status', 'expense_date']
    search_fields = ['description', 'vendor', 'invoice_number']
    ordering = ['-expense_date']


class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Expense.objects.select_related('budget', 'requested_by', 'approved_by').all()
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated]


class DeliveryListCreateView(generics.ListCreateAPIView):
    queryset = Delivery.objects.select_related('ordered_by', 'received_by').all()
    serializer_class = DeliverySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'priority', 'order_date']
    search_fields = ['item_name', 'supplier', 'description']
    ordering = ['-order_date']


class DeliveryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Delivery.objects.select_related('ordered_by', 'received_by').all()
    serializer_class = DeliverySerializer
    permission_classes = [permissions.IsAuthenticated]


class FinancialReportListCreateView(generics.ListCreateAPIView):
    queryset = FinancialReport.objects.select_related('generated_by').all()
    serializer_class = FinancialReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['report_type', 'period_start', 'period_end']
    ordering = ['-period_end']


class FinancialReportDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FinancialReport.objects.select_related('generated_by').all()
    serializer_class = FinancialReportSerializer
    permission_classes = [permissions.IsAuthenticated]


class BudgetAllocationListCreateView(generics.ListCreateAPIView):
    queryset = BudgetAllocation.objects.select_related('budget').all()
    serializer_class = BudgetAllocationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['budget', 'department']
    search_fields = ['department', 'description']


class BudgetAllocationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BudgetAllocation.objects.select_related('budget').all()
    serializer_class = BudgetAllocationSerializer
    permission_classes = [permissions.IsAuthenticated]
