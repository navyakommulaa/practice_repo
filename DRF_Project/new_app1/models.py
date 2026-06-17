from django.db import models

class NewModel(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    role = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
