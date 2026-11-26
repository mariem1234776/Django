from django. contrib import admin
from .models import Appointment

# Register your models here.
#admin.site.register(Appointment)
#class AppointmentAdminPers(admin.ModelAdmin):
   #list_display = ('reason', 'status', 'duration_minutes', 'appointment_date', 'doctor', 'patient')
#admin.site.register(Appointment, AppointmentAdminPers)
@admin.action(description='make them confirmed')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')

@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'appointment_date')
    list_editable = ('status',)
    search_fields = ('status','reason')
    ordering = ('-appointment_date',)
    list_per_page = 2
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status', 'prescription')
        }),
       ('date + duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('patient + doctor', {
            'fields': ('doctor', 'patient')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at'),
        }),
    )
    readonly_fields = ('created_at', 'updated_at')