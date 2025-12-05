# from django.db import models
# Create your models here.
from django.db import models

# Create your models here.

class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=50,default="unknown")#NEW FIELD
    
    def __str__(self):
        return f"{self.name} ({self.age})"
    
class Course(models.Model): 
    course=models.CharField(max_length=100)
    duration=models.IntegerField()
    fees=models.IntegerField() 
    
    def __str__(self):
        return f"{self.course} ({self.duration})"
   
 
class Employees(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    contact=models.IntegerField()
    salary=models.IntegerField()
    city = models.CharField(max_length=50,default="unknown")#NEW FIELD
    
    def __str__(self):
        return f"{self.name} ({self.age})"
    
class Course(models.Model): 
    course=models.CharField(max_length=100)
    duration=models.IntegerField()
    fees=models.IntegerField() 
    trainer = models.CharField(max_length=100,default="Trainer")
    description = models.TextField(default="No description available")
    active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.course