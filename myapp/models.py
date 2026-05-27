from django.db import models
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User

# Create your models here.

gen=[
    ('Male','Male'),
    ('Female','Female'),
    ('Others','Others'),
]

training_mode=[
    ('Live Online','Live Online'),
    ('Classroom','Classroom'),
]

place=[
    ('Technopark TVM','Technopark TVM'),
    ('Thampanoor TVM','Thampanoor TVM'),
    ('Kochi','Kochi'),
    ('Nagercoil','Nagercoil'),
    ('online','Online'),
]

# timings=[
#     ('Between 8am - 10am','Between 8am - 10am'),
#     ('Between 9am - 1pm','Between 9am - 1pm'),
#     ('Between 1pm - 6pm','Between 1pm - 6pm'),
#     ('Between 6pm - 10pm','Between 6pm - 10pm'),
# ]

class Category(models.Model):
    name=models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Course(models.Model):
    name=models.CharField(max_length=100)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name

class Register(models.Model):
    name=models.CharField(max_length=50)
    dob=models.DateField(null=True)
    gender=models.CharField(max_length=20,choices=gen)
    education=models.CharField(max_length=50)
    mobile=models.CharField(max_length=10)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=128,null=True,blank=True)
    is_first_login = models.BooleanField(default=True)
    guardian_name=models.CharField(max_length=50)
    guardian_occ=models.CharField(max_length=50)
    guardian_mobile=models.CharField(max_length=10)
    courses= models.ForeignKey(Course,on_delete=models.CASCADE)
    training=models.CharField(max_length=20,choices=training_mode)
    location=models.CharField(max_length=50,choices=place)
    timing=models.CharField(max_length=100)
    address=models.CharField(max_length=200)
    country=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    city=models.CharField(max_length=50)
    pincode=models.CharField(max_length=50)
    profile_pic=models.ImageField(upload_to='profile_pics/',null=True,blank=True)
    
    class Meta:
        verbose_name_plural="Register"
        
    def __str__(self):
        return self.name
    

class Enrollment(models.Model):
    user=models.ForeignKey(Register,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.user} - {self.course}"
    