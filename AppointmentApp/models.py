
from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator


class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        upload_to="prescriptions/",
        validators=[FileExtensionValidator(["pdf"])]
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(default=30)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    appointment_date = models.DateTimeField()

    doctor = models.ForeignKey(
        "AccountApp.Doctor",
        on_delete=models.CASCADE,
        related_name="appointments"
    )

    patient = models.ForeignKey(
        "AccountApp.Patient",
        on_delete=models.CASCADE,
        related_name="appointments"
    )

    def clean(self):
        super().clean()

        date_changed = self._state.adding

        if not self._state.adding and self.pk:
            old_date = Appointment.objects.filter(
                pk=self.pk
            ).values_list(
                "appointment_date",
                flat=True
            ).first()

            date_changed = old_date != self.appointment_date

        if date_changed and self.appointment_date:
            if self.appointment_date <= timezone.now():
                raise ValidationError({
                    "appointment_date":
                    "Appointment date cannot be in the past."
                })

    class Meta:
        ordering = ["appointment_date"]

        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unicite_patient_doctor_date",
                violation_error_message=
                "This doctor already has an appointment at this date and time."
            )
        ]

    def __str__(self):
        return (
            f"Rendez-vous avec Dr {self.doctor.username} "
            f"pour {self.patient.username} "
            f"le {self.appointment_date}"
        )
