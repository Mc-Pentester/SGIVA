from rest_framework import serializers
from .models import Budget, Expense, Delivery, FinancialReport, BudgetAllocation


class BudgetSerializer(serializers.ModelSerializer):
    remaining_amount = serializers.ReadOnlyField()
    
    class Meta:
        model = Budget
        fields = ['id', 'name', 'fiscal_year', 'total_amount', 'allocated_amount', 
                  'remaining_amount', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ExpenseSerializer(serializers.ModelSerializer):
    budget_name = serializers.CharField(source='budget.name', read_only=True)
    requested_by_name = serializers.CharField(source='requested_by.get_full_name', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.get_full_name', read_only=True)
    
    class Meta:
        model = Expense
        fields = ['id', 'budget', 'budget_name', 'category', 'description', 'amount', 
                  'expense_date', 'status', 'requested_by', 'requested_by_name', 
                  'approved_by', 'approved_by_name', 'approval_date', 'receipt', 
                  'invoice_number', 'vendor', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class DeliverySerializer(serializers.ModelSerializer):
    ordered_by_name = serializers.CharField(source='ordered_by.get_full_name', read_only=True)
    received_by_name = serializers.CharField(source='received_by.get_full_name', read_only=True)
    
    class Meta:
        model = Delivery
        fields = ['id', 'item_name', 'description', 'quantity', 'unit', 'unit_price', 
                  'total_price', 'supplier', 'order_date', 'expected_delivery_date', 
                  'actual_delivery_date', 'status', 'priority', 'delivery_address', 
                  'ordered_by', 'ordered_by_name', 'received_by', 'received_by_name', 
                  'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'total_price', 'created_at', 'updated_at']


class FinancialReportSerializer(serializers.ModelSerializer):
    generated_by_name = serializers.CharField(source='generated_by.get_full_name', read_only=True)
    
    class Meta:
        model = FinancialReport
        fields = ['id', 'report_type', 'period_start', 'period_end', 'total_income', 
                  'total_expenses', 'net_balance', 'generated_by', 'generated_by_name', 
                  'notes', 'pdf_file', 'created_at']
        read_only_fields = ['id', 'net_balance', 'created_at']


class BudgetAllocationSerializer(serializers.ModelSerializer):
    budget_name = serializers.CharField(source='budget.name', read_only=True)
    remaining_amount = serializers.ReadOnlyField()
    
    class Meta:
        model = BudgetAllocation
        fields = ['id', 'budget', 'budget_name', 'department', 'allocated_amount', 
                  'spent_amount', 'remaining_amount', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
