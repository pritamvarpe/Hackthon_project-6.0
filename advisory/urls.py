from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('input/', views.farm_input, name='farm_input'),
    path('recommendation/<int:recommendation_id>/', views.recommendation, name='recommendation'),
    path('about/', views.about, name='about'),
]