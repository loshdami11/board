from django.contrib import admin
from .models import Board


class BoardAdmin(admin.ModelAdmin):
    list_display = ['text', 'date_created']


admin.site.register(Board, BoardAdmin)
