# doctors/admin.py
from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'specialization', 'phone', 'email', 'gender')
    list_filter = ('specialization', 'gender')
    search_fields = ('full_name', 'specialization', 'email', 'phone')
    ordering = ('full_name',)
    fieldsets = (
        (None, {'fields': ('full_name', 'email', 'phone', 'specialization', 'address', 'gender')}),
    )

    class Media:
        css = {
            'all': ('admin/custom.css',)  # Doctor админ панелине CSS кошуу
        }
