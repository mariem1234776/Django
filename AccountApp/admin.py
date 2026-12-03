from django.contrib import admin
from .models import *
from AppointmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# Register your models here.
admin.site.register(User)

#classApointementStacked(admin.TabularInline):
class ApointementStacked(admin.StackedInline):
    model = Appointment
    extra = 1

  
class DoctorPersonClass(admin.ModelAdmin):
  inlines = [ApointementStacked,] 
  def save_model(self , request ,obj ,form ,change ):
     if not change:
          obj.set_password(obj.password)
          return super().save_model(request ,obj ,form ,change )
admin.site.register(Doctor, DoctorPersonClass)
class PatientPersoClass(admin.ModelAdmin):
  inlines = [ApointementStacked,] 
  def save_model(self , request ,obj ,form ,change ):
     if not change:
          obj.set_password(obj.password)
          return super().save_model(request ,obj ,form ,change )


admin.site.register(Patient,PatientPersoClass)
admin.site.register(Specialty)