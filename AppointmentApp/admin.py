
from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class DateAppointementFilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "filter"

    def lookups(self, request, model_admin):
        return (
            ("today", "Today"),
            ("upcoming", "Upcoming app"),
            ("week", "This week"),
        )

    def queryset(self, request, queryset):
        now = timezone.now()
        today = timezone.localdate()

        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)

        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gt=today)

        if self.value() == "week":
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)

            return queryset.filter(appointment_date__range=(start, end))

        return queryset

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
    list_filter = ('status', 'appointment_date',DateAppointementFilter)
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

 