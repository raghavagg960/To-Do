from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    discription = models.TextField()
    due_date = models.DateField()
    priority = models.CharField(
        max_length=10,
        choices = [('high', 'High'), ('medium', 'Medium'), ('low', 'Low')],
        default = 'low')

    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title