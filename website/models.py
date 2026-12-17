from django.db import models

# Create your models here.
class location(models.Model):
    city=models.CharField(max_length=100)
    address=models.CharField(max_length=100,null=True, blank=True)
    state=models.CharField(max_length=100,null=True, blank=True)
    country=models.CharField(max_length=50,null=True, blank=True)
    zipcode=models.CharField(max_length=15,null=True, blank=True)

class qualification(models.Model):
    name=models.CharField(max_length=100)

class jobs(models.Model):
    jtitle=models.CharField(max_length=100)
    exp=models.IntegerField(default=0)
    lid=models.ForeignKey(location, blank=True, null=True, default=None, on_delete=models.SET_NULL)
    salary=models.IntegerField(default=0)
    qualid=models.ForeignKey(qualification, blank=True, null=True, default=None, on_delete=models.SET_NULL)
    skills=models.TextField(blank=True, null=True)
    jobdesc=models.TextField(blank=True, null=True)
    jobtype=models.CharField(max_length=50)

class applications(models.Model):
    apjid=models.ForeignKey(jobs, blank=True, null=True, default=None, on_delete=models.SET_NULL)
    fname=models.CharField(max_length=50)
    lname=models.CharField(max_length=50)
    email=models.CharField(max_length=200)
    location=models.CharField(max_length=100,null=True, blank=True)
    contact=models.CharField(max_length=15,null=True, blank=True)
    attachment=models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    otherattachment=models.FileField(upload_to='documents/')
    shortdesc=models.TextField(blank=True, null=True)
    
class feedbackform(models.Model):
    name=models.CharField(max_length=70)
    emailid=models.CharField(max_length=100)
    subject=models.CharField(max_length=100,null=True, blank=True)
    message=models.TextField(max_length=600, blank=True, null=True)
    
class newsletter(models.Model):
    emailid=models.CharField(max_length=100)
    
