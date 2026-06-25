from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class Budget(models.Model):
    FISCAL_YEAR_CHOICES = [
        (2024, '2024'),
        (2025, '2025'),
        (2026, '2026'),
    ]
    
    name = models.CharField(max_length=200)
    fiscal_year = models.IntegerField(choices=FISCAL_YEAR_CHOICES)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'finance_budgets'
        verbose_name = _('Budget')
        verbose_name_plural = _('Budgets')
        ordering = ['-fiscal_year', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.fiscal_year}"
    
    @property
    def remaining_amount(self):
        return self.total_amount - self.allocated_amount


class Expense(models.Model):
    CATEGORIES = [
        ('personnel', _('Personnel')),
        ('equipment', _('Equipment')),
        ('maintenance', _('Maintenance')),
        ('infrastructure', _('Infrastructure')),
        ('agriculture', _('Agriculture')),
        ('administration', _('Administration')),
        ('transport', _('Transport')),
        ('other', _('Other')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('approved', _('Approved')),
        ('rejected', _('Rejected')),
        ('paid', _('Paid')),
    ]
    
    budget = models.ForeignKey(Budget, on_delete=models.SET_NULL, null=True, related_name='expenses')
    category = models.CharField(max_length=50, choices=CATEGORIES)
    description = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    expense_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='expenses_requested')
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='expenses_approved')
    approval_date = models.DateField(null=True, blank=True)
    receipt = models.FileField(upload_to='expense_receipts/', blank=True)
    invoice_number = models.CharField(max_length=100, blank=True)
    vendor = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'finance_expenses'
        verbose_name = _('Expense')
        verbose_name_plural = _('Expenses')
        ordering = ['-expense_date']
    
    def __str__(self):
        return f"{self.category} - {self.amount} - {self.expense_date}"


class Delivery(models.Model):
    STATUS_CHOICES = [
        ('ordered', _('Ordered')),
        ('shipped', _('Shipped')),
        ('delivered', _('Delivered')),
        ('cancelled', _('Cancelled')),
    ]
    
    PRIORITY_CHOICES = [
        ('low', _('Low')),
        ('medium', _('Medium')),
        ('high', _('High')),
        ('urgent', _('Urgent')),
    ]
    
    item_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    quantity = models.PositiveIntegerField()
    unit = models.CharField(max_length=50)  # e.g., 'pieces', 'kg', 'liters'
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    supplier = models.CharField(max_length=200)
    order_date = models.DateField()
    expected_delivery_date = models.DateField()
    actual_delivery_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ordered')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    delivery_address = models.TextField()
    ordered_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='deliveries_ordered')
    received_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries_received')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'finance_deliveries'
        verbose_name = _('Delivery')
        verbose_name_plural = _('Deliveries')
        ordering = ['-order_date']
    
    def __str__(self):
        return f"{self.item_name} - {self.quantity} {self.unit}"
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)


class FinancialReport(models.Model):
    REPORT_TYPES = [
        ('monthly', _('Monthly Report')),
        ('quarterly', _('Quarterly Report')),
        ('annual', _('Annual Report')),
        ('custom', _('Custom Report')),
    ]
    
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    period_start = models.DateField()
    period_end = models.DateField()
    total_income = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_expenses = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    generated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='reports_generated')
    notes = models.TextField(blank=True)
    pdf_file = models.FileField(upload_to='financial_reports/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'finance_reports'
        verbose_name = _('Financial Report')
        verbose_name_plural = _('Financial Reports')
        ordering = ['-period_end']
    
    def __str__(self):
        return f"{self.get_report_type_display()} - {self.period_start} to {self.period_end}"
    
    def save(self, *args, **kwargs):
        self.net_balance = self.total_income - self.total_expenses
        super().save(*args, **kwargs)


class BudgetAllocation(models.Model):
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, related_name='allocations')
    department = models.CharField(max_length=100)
    allocated_amount = models.DecimalField(max_digits=10, decimal_places=2)
    spent_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'budget_allocations'
        verbose_name = _('Budget Allocation')
        verbose_name_plural = _('Budget Allocations')
        unique_together = ['budget', 'department']
    
    def __str__(self):
        return f"{self.budget.name} - {self.department}"
    
    @property
    def remaining_amount(self):
        return self.allocated_amount - self.spent_amount
