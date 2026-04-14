# lostfound/admin.py
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'status', 'reported_by', 'date_reported')
    list_filter = ('category', 'status', 'date_reported')
    search_fields = ('name', 'description', 'reported_by__username')
    ordering = ('-date_reported',)
    readonly_fields = ('date_reported',)