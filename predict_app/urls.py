from django.contrib import admin
from django.urls import path
from predict_app import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home', views.index, name='home'),
    path('predict', views.predict, name='predict'),
    path('report', views.report, name='report')
]
