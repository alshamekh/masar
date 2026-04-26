from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('dashboard/', views.dashboard, name='dashboard_page'),

    path('users/', views.users_page, name='users_page'),
    path('users/add/', views.add_user_page, name='add_user_page'),
    path('users/<int:pk>/edit/', views.edit_user_page, name='edit_user_page'),
    path('users/<int:pk>/delete/', views.delete_user_page, name='delete_user_page'),

    path('cars/', views.cars_page, name='cars_page'),
    path('cars/add/', views.add_car_page, name='add_car_page'),
    path('cars/<int:pk>/edit/', views.edit_car_page, name='edit_car_page'),
    path('cars/<int:pk>/delete/', views.delete_car_page, name='delete_car_page'),

    path('branches/', views.branches_page, name='branches_page'),
    path('branches/add/', views.add_branch_page, name='add_branch_page'),
    path('branches/<int:pk>/edit/', views.edit_branch_page, name='edit_branch_page'),
    path('branches/<int:pk>/delete/', views.delete_branch_page, name='delete_branch_page'),

    path('invoices/', views.invoices_page, name='invoices_page'),
    path('invoices/add/', views.add_invoice_page, name='add_invoice_page'),
    path('invoices/<int:pk>/', views.invoice_detail_page, name='invoice_detail_page'),
    path('invoices/<int:pk>/pdf/', views.invoice_pdf_view, name='invoice_pdf_view'),
    path('invoices/<int:pk>/edit/', views.edit_invoice_page, name='edit_invoice_page'),
    path('invoices/<int:pk>/delete/', views.delete_invoice_page, name='delete_invoice_page'),

    path('delivery/', views.delivery_page, name='delivery_page'),
    path('delivery/add/', views.add_delivery_page, name='add_delivery_page'),
    path('delivery/<int:pk>/edit/', views.edit_delivery_page, name='edit_delivery_page'),
    path('delivery/<int:pk>/delete/', views.delete_delivery_page, name='delete_delivery_page'),

    path('profile/', views.profile_page, name='profile_page'),
    path('notifications/', views.notifications_page, name='notifications_page'),
    path('apps/', views.apps_page, name='apps_page'),
    path('language/', views.language_page, name='language_page'),
    path('smart-search/', views.smart_search, name='smart_search'),
    path('logout/', views.logout_view, name='logout_view'),
]
