from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['user', 'title', 'discription', 'due_date', 'priority', 'completed', 'created_at']
    search_fields = ['title']
    list_filter = ['priority', 'completed']