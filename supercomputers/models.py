from django.db import models

# Create your models here.
class Supercomputer(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=200)
    cores = models.IntegerField()
    ram = models.IntegerField()  # in TB
    storage = models.IntegerField()  # in TB
    teraflops = models.IntegerField()
    operating_system = models.CharField(max_length=200)

    def __str__(self): 
        return self.name