from datetime import datetime

from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE)
    reason = models.TextField()
    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[FileExtensionValidator(['pdf'])],
    )
    status = models.CharField(max_length=9, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'], name='unique_doctor_appointment_date'
            )
        ]
        ordering = ['appointment_date']

    def clean(self):
        super().clean()
        date = self.appointment_date
        if not isinstance(date, datetime):
            return
        if timezone.is_naive(date):
            date = timezone.make_aware(date)
        if date > timezone.now():
            return
        if self._state.adding or not Appointment.objects.filter(
            pk=self.pk, appointment_date=date
        ).exists():
            raise ValidationError({
                'appointment_date': 'La date du rendez-vous doit être dans le futur.'
            })
