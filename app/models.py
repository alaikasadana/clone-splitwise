from django.db import models

# Create your models here.
class User(models.Model):
   Name = models.CharField(max_length=100)
   Email = models.EmailField(unique=True)
   Password = models.CharField(max_length=20)

class Department(models.Model):
    d_name = models.CharField(max_length=50)
    d_head = models.CharField(max_length=50)

   
class Employee(models.Model):
    name = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

 
class query(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Query=models.TextField()
    department=models.CharField(max_length=50)
    status=models.CharField(max_length=50,default='pending')
    admin_rep=models.CharField(blank=True)

