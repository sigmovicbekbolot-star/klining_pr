# patients/admin.py
from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'doctor', 'appointment_date', 'appointment_time', 'phone', 'birth_date')
    list_filter = ('doctor', 'appointment_date')
    search_fields = ('full_name', 'phone', 'complaint', 'address')
    ordering = ('appointment_date', 'appointment_time')
    fieldsets = (
        (None, {'fields': ('full_name', 'phone', 'address', 'birth_date', 'complaint')}),
        ('Приём к врачу', {'fields': ('doctor', 'appointment_date', 'appointment_time')}),
    )

    class Media:
        css = {
            'all': ('admin/custom.css',)  # Patient админ панелине CSS кошуу
        }
