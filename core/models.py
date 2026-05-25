from django.db import models

# Create your models here.
class Flight (models.Model):
    f=models.CharField(max_length=10)

    def __str__(self):
        return self.f

class booking(models.Model):
    name=models.CharField(max_length=20)
    flight=models.ForeignKey(Flight,on_delete=models.CASCADE,related_name='raghu')

    def __str__(self):
        return self.name