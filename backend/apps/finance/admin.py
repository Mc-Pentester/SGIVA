from django.contrib import admin
from .models import Budget, Expense, Delivery, FinancialReport, BudgetAllocation


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['name', 'fiscal_year', 'total_amount', 'allocated_amount']
    list_filter = ['fiscal_year']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['budget', 'category', 'amount', 'expense_date', 'status', 'requested_by']
    list_filter = ['category', 'status', 'expense_date']
    search_fields = ['description', 'vendor', 'invoice_number']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['item_name', 'quantity', 'unit', 'total_price', 'status', 'order_date']
    list_filter = ['status', 'priority', 'order_date']
    search_fields = ['item_name', 'supplier', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(FinancialReport)
class FinancialReportAdmin(admin.ModelAdmin):
    list_display = ['report_type', 'period_start', 'period_end', 'total_income', 'total_expenses', 'net_balance']
    list_filter = ['report_type', 'period_start', 'period_end']
    search_fields = ['notes']
    readonly_fields = ['created_at']


@admin.register(BudgetAllocation)
class BudgetAllocationAdmin(admin.ModelAdmin):
    list_display = ['budget', 'department', 'allocated_amount', 'spent_amount']
    list_filter = ['budget', 'department']
    search_fields = ['department', 'description']
    readonly_fields = ['created_at', 'updated_at']
