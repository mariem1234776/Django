from django.contrib import admin
from .models import *
from AppointmentApp.models import Appointment

# Register your models here.
admin.site.register(User)

#classApointementStacked(admin.TabularInline):
class ApointementStacked(admin.StackedInline):
    model = Appointment
    extra = 1

  
class DoctorPersonAdmin(admin.ModelAdmin):
  inlines = [ApointementStacked,] 
admin.site.register(Doctor, DoctorPersonAdmin)

admin.site.register(Patient)
admin.site.register(Speciality)