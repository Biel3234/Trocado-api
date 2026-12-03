from django.contrib import admin

from .models import Account, Category, Transaction


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'type', 'initial_balance', 'is_active', 'created_at')
    list_filter = ('type', 'is_active')
    search_fields = ('name', 'user__email')
    list_select_related = ('user',)
    autocomplete_fields = ('user',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'user', 'icon', 'color')
    list_filter = ('type',)
    search_fields = ('name', 'user__email')
    list_select_related = ('user',)
    autocomplete_fields = ('user',)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'type', 'amount', 'date', 'account', 'category')
    list_filter = ('type', 'date', 'account__type')
    search_fields = ('title', 'notes', 'user__email')
    list_select_related = ('user', 'account', 'category')
    autocomplete_fields = ('user', 'account', 'category')
    date_hierarchy = 'date'
    readonly_fields = ('created_at', 'updated_at')
