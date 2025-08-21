from django.db import models

class Task(models.Model):
    TODO = 'TODO'
    IN_PROGRESS = 'INPROG'
    DONE = 'DONE'
    STATUS_CHOICES = [
        (TODO, 'To do'),
        (IN_PROGRESS, 'In progress'),
        (DONE, 'Done'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=TODO)
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
