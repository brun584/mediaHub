from django.contrib import admin
from .models import Transactions

# Register your models here.
@admin.register(Transactions)
class TransactionsAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone_number', 'amount', 'transaction_date', 'transaction_id', 'status')
    list_filter = ('transaction_date', 'status')
    search_fields = ('name', 'phone_number', 'transaction_id', 'mpesa_receipt_number')
    readonly_fields = ('transaction_date', 'date_created')