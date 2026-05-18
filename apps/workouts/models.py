from django.db import models
from django.conf import settings

class Workout(models.Model):
    WORKOUT_TYPES = [
        ('RUN', 'Running'),
        ('LIFT', 'Weightlifting'),
        ('CYCLE', 'Cycling'),
        ('SWIM', 'Swimming'),
        ('YOGA', 'Yoga'),
        ('OTHER', 'Other'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    workout_type = models.CharField(max_length=10, choices=WORKOUT_TYPES)
    duration_minutes = models.IntegerField()
    calories_burned = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_workout_type_display()} - {self.duration_minutes}m"
