from django.db import models

# Create your models here.
# models for taking student personal details
class Student(models.Model):
    full_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    level = models.CharField(max_length=10) 
    programme = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.full_name}"
    