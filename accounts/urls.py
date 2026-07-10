from django.urls import path
from . import views

urlpatterns = [
    path('registerUser/', views.registerUser, name='registerUser'),
    path('registerRestaurant/', views.registerVendor, name='registerVendor'),
    path('registerRestaurant/', views.registerVendor, name='registerRestaurant'),

    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('myAccount/', views.myAccount, name='myAccount'),
    path('custdashboard/', views.custdashboard, name='custdashboard'),
    path('vendordashboard/', views.vendordashboard, name='vendordashboard'),
]
