from django.db import models

# Create your models here.
class Students(models.Model):
  cID=models.AutoField(primary_key=True) 
  cName=models.CharField(max_length=20, blank=False)
  cSex=models.CharField(max_length=1, default='F')
  cBirthday=models.DateField(blank=False)
  # cBirthday=models.DateField(auto_now_add=True)
  # cBrithday=models.DateField(auto_now=True)
  cEmail=models.CharField(max_length=100, blank=False)
  cPhone=models.CharField(max_length=50, blank=False)
  cAddr=models.CharField(max_length=255, blank=False)
  cHeight=models.IntegerField(blank=False)
  cWeight=models.IntegerField(blank=False)
  
  
  