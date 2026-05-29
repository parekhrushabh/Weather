from rest_framework import serializers
from weather_app import models

class SearchHistorydata(serializers.ModelSerializer):
    class Meta:
        model = models.SearchHistory
        fields = '__all__'