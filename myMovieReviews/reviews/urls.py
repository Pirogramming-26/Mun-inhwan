from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('', views.review_list, name='review_list'),
    path('movie/<int:pk>/', views.review_detail, name='review_detail'),
    path('director/<int:pk>/', views.director_detail, name='director_detail'),
]