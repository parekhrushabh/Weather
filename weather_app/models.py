from django.db import models

# Create your models here.

class SearchHistory(models.Model):
    city = models.CharField(max_length=120)
    temprature = models.FloatField()
    description = models.CharField(max_length=255)
    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    icon = models.CharField(max_length=22)
    searched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.city