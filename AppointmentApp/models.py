from django.db import models
from AccountApp.models import Doctor, Patient
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription= models.FileField(
        blank=True,
        upload_to='prescriptions/'
    )
    class Status(models.TextChoices):
        PENDING= "PENDING" , "En attente"
        CONFIRMED="CONFIRMED" , "confirme"
        CANCELLED="CANCELLED" , "annulé"
    status = models.CharField(max_length=10 , choices=Status.choices,default=Status.PENDING)
    duration_minutes = models.PositiveBigIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="appointments")
    #patient = models.ForeignKey("AccountApp.Patient", on_delete=models.CASCADE, related_name="appointments")
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointments")


    def clean(self):
        modified_date = self._state.adding or (
             Appointment.objects.filter(pk=self.pk, appointment_date= self.appointment_date).exists()       )
        # Check if the appointment date is in the past
        if modified_date and self.appointment_date <= timezone.now():
            raise ValidationError("Appointment date cannot be in the past.")
        
 
    class Meta:
            ordering = ['-appointment_date']
            constraints = [
                 models.UniqueConstraint(fields=['doctor', 'appointment_date'], 
                                         name='unicite_patient-doctor-date',
                                         violation_error_message="This doctor already has an appointment at this date and time.")
                 ]

    def __str__(self):
        return f"rdv pour la raison {self.reason} avec le docteur {self.doctor.username} et le patient {self.patient.username} le {self.appointment_date}"