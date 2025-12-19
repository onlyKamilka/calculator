from django.contrib import admin
from .models import History


@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'operation', 'number1', 'number2', 'result', 'timestamp')
    list_filter = ('operation', 'timestamp', 'user')
    search_fields = ('user__username', 'number1', 'number2', 'result')
