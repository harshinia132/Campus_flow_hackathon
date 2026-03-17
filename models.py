from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    deadline = models.CharField(max_length=100)
    priority = models.CharField(max_length=50, default="Medium")

    def __str__(self):
        return self.title