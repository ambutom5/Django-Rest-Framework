from django.db import models

# Create your models here.

class StudentDb(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    course = models.CharField(max_length=100)
    place = models.CharField(max_length=100)

    def __str__(self):
        return self.name
