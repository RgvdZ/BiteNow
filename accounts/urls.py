from django.urls import path
from . import views

urlpatterns = [
    path('registerUser/', views.registerUser, name='registerUser'),
    path('registerRestaurant/', views.registerVendor, name='registerRestaurant')

]
