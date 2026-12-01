from django.db import models
from django.core.validators import FileExtensionValidator
# Create your models here.
class status(models.TextChoices):
    PENDING = 'Pending', 'Pending'
    ACCEPTED = 'Accepted', 'Accepted'
    REJECTED = 'Rejected', 'Rejected'
class Appointment(models.Model):
    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[
            FileExtensionValidator(allowed_extensions=['pdf'])
        ]
    )
    status = models.CharField(choices=status.choices, default=status.PENDING, max_length=10)
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    patient = models.ForeignKey('AccountApp.patient', on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey('AccountApp.doctor', on_delete=models.CASCADE, related_name='appointments')
    

    
        
    