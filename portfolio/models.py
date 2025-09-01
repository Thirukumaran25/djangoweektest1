from django.db import models

# Create your models here.
class Project(models.Model):
    title=models.CharField()
    description=models.TextField()
    image=models.ImageField(upload_to='projects/')
    link=models.URLField(blank=True)

    def __str__(self):
        return self.title

class Skill(models.Model):
    name=models.CharField()
    proficiency=models.IntegerField()

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name=models.CharField()
    email=models.EmailField()
    message=models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


