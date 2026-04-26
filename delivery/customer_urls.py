from django.urls import path
from . import customer_views

urlpatterns = [
    path("", customer_views.customer_list, name="customer_list"),
    path("add/", customer_views.customer_add, name="customer_add"),
    path("edit/<int:id>/", customer_views.customer_edit, name="customer_edit"),
    path("delete/<int:id>/", customer_views.customer_delete, name="customer_delete"),
]
