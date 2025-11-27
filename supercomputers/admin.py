from django.contrib import admin

from .models import Supercomputer


@admin.register(Supercomputer)
class SupercomputerAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'cores', 'ram', 'storage', 'teraflops')
    search_fields = ('name', 'country', 'operating_system')