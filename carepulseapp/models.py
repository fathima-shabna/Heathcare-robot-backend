
from django.db import models

# Create your models here.
class LoginTable(models.Model):
    username = models.CharField(max_length=100, null=True, blank=True)
    password = models.CharField(max_length=100, null=True, blank=True)
    usertype = models.CharField(max_length=100, null=True, blank=True)

class UserTable(models.Model):
    loginid = models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=100, null=True, blank=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    email = models.CharField(max_length=100, null=True)
    phone = models.BigIntegerField(null=True, blank=True)

# class MedicalReport(models.Model):
#     userid = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
#     haemoglobin = models.FloatField(blank=True, null=True)
#     rbc_count = models.FloatField(blank=True, null=True)
#     wbc_count = models.FloatField(blank=True, null=True)   
#     platelet_count = models.FloatField(blank=True, null=True)
#     hematocrit = models.FloatField(blank=True, null=True)
#     glucose = models.FloatField(blank=True, null=True)  
#     cholesterol = models.FloatField(blank=True, null=True)
#     creatinine = models.FloatField(blank=True, null=True)  
#     urea = models.FloatField(blank=True, null=True)
#     remarks = models.TextField(blank=True, null=True)

class PredictionHistory(models.Model):
    userid = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    result = models.CharField(max_length=255, null=True, blank=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    createdAt = models.DateField(auto_now_add=True)

class AlertMessage(models.Model):
    userid = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    scheduled_time = models.DateTimeField(null=True, blank=True)
    date = models.DateField(auto_now_add=True, null=True, blank=True)

class Medicine(models.Model):
    userid = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='medicine/', null=True, blank=True)
    dosage = models.CharField(max_length=100, null=True, blank=True)
    manufacturer = models.CharField(max_length=100, null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    quantity_in_stock = models.PositiveIntegerField(default=0)
    remarks = models.CharField(max_length=255, null=True, blank=True)
    createdAt = models.DateField(auto_now_add=True)

    # def __str__(self):
    #     return self.name

class Report(models.Model):
    userid = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, null=True, blank=True)
    report = models.FileField(upload_to='reports/', null=True, blank=True)
    uploadedAt = models.DateField(auto_now_add=True)