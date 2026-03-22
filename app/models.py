from django.db import models


class Category(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Project(models.Model):
    name=models.CharField(max_length=255)
    description=models.TextField()
    company=models.CharField(max_length=200)
    link = models.URLField(blank=True)
    image = models.ImageField(upload_to='projects/')
    category=models.ForeignKey(Category,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Skill(models.Model):
    name=models.CharField(max_length=255)
    experience_year=models.DecimalField(max_digits=4,decimal_places=0,blank=True,null=True)

    def __str__(self):
        return self.name

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()