from django.urls import path,include
from weather_app import views

urlpatterns = [

    path('',views.weather_dashboard_view,name='weather_dashboard_view'),

]