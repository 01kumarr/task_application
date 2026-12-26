from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Task(models.Model):

    title = models.CharField(max_length=200)
    description = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)

    # auto_now_add: set the field to the current date and time when the object is created
    created_at = models.DateTimeField(auto_now_add=True)

    # auto_now: set the field to the current date and time when the object is updated
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.created_at and self.updated_at and self.created_at > self.updated_at:
            raise ValidationError("Created at cannot be greater than updated at")