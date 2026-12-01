from django.db import models
from django.contrib.auth.models import AbstractUser 
from django.core.validators import MinLengthValidator, RegexValidator 
from django.utils import timezone
from django.core.exceptions import ValidationError
def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("Birthdate must be in the past.")

    
    
class User(AbstractUser):
    pass
class speciality(models.Model):
    name = models.CharField()
    class Meta:
        verbose_name = 'Speciality'
        verbose_name_plural = 'Specialities'
        
    def __str__(self):
        return self.name



class doctor(User):
    liscence_number = models.CharField(max_length=20, unique=True, validators=[MinLengthValidator(5)] )
    specialties = models.ManyToManyField( speciality, related_name='doctors',blank=True)
    class Meta:
            verbose_name = 'Doctor'
            verbose_name_plural = 'Doctors'
            ordering=['liscence_number']
    def __str__(self):
            return self.first_name + ' ' + self.last_name
    


class patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[RegexValidator(r'^\d{8}$')])
# Create your models here.
    phone_number = models.CharField(max_length=8, validators=[RegexValidator(r'^\d{8}$')],)
    #birthdate = models.DateField(validators=[validate_past_date])
    birthdate = models.DateField() 
    def clean(self):
        super().clean()
        if self.birthdate >= timezone.localdate():
            raise ValidationError("Birthdate must be in the past.")
    class Meta:
                verbose_name = 'Patient' 
                verbose_name_plural = 'Patients'
                ordering=['national_id'] #tri pendant l affichage
    def __str__(self):  
                return self.first_name + ' ' + self.last_name