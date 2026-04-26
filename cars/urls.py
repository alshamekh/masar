from django.urls import path
from .views import home, car_detail, add_car

urlpatterns = [
    path('', home, name='home'),
    path('car/<int:id>/', car_detail, name='car_detail'),
    path('add/', add_car, name='add_car'),
]
