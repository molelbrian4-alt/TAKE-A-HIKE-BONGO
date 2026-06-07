from django.urls import path
from . import views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('tours/', views.tours, name='tours'),
    path('book/', views.customer_booking, name='customer_booking'),
    path('booking-success/', views.booking_success, name='booking_success'),
    
    # Admin dashboard
    path('md_dashboard/', views.md_dashboard, name='md_dashboard'),
    path('md_dashboard_verify/', views.md_dashboard_verify, name='md_dashboard_verify'),
    
    # Customer management
    path('edit/<int:id>/', views.edit_customer, name='edit_customer'),
    path('delete/<int:id>/', views.delete_customer, name='delete_customer'),
    path('toggle-status/<int:id>/', views.toggle_status, name='toggle_status'),
    path('add-note/<int:id>/', views.add_note, name='add_note'),
]
