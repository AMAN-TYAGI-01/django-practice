from django.db import models

# Create your models here.

class Practice(models.Model):
    Pra_name=models.CharField(max_length=55)
    Pra_email=models.EmailField()
    Pra_image=models.ImageField(upload_to='image/')
    Pra_resume=models.FileField(upload_to='resume/')
    Pra_password=models.CharField(max_length=55)