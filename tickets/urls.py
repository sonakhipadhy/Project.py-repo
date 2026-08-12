from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('auth/login/', views.login_view, name='login'),
    path('auth/register/passenger/', views.register_passenger_view, name='register_passenger'),
    path('auth/register/operator/', views.register_operator_view, name='register_operator'),
    path('auth/logout/', views.logout_view, name='logout'),
    path('auth/profile/', views.profile_view, name='profile'),
    path('auth/forgot-password/', views.forgot_password_view, name='forgot_password'),

    # Passenger
    path('', views.home_view, name='home'),
    path('buses/search/', views.search_buses_view, name='search_buses'),
    path('buses/select-seats/<int:schedule_id>/', views.seat_selection_view, name='seat_selection'),
    path('booking/process/<int:schedule_id>/', views.process_booking_view, name='process_booking'),
    path('booking/payment/', views.payment_view, name='payment_gateway'),
    path('booking/confirmation/<str:booking_id>/', views.booking_confirmation_view, name='booking_confirmation'),
    path('passenger/dashboard/', views.passenger_dashboard_view, name='passenger_dashboard'),
    path('booking/cancel/<str:booking_id>/', views.cancel_booking_view, name='cancel_booking'),
    path('ticket/pdf/<str:booking_id>/', views.ticket_pdf_view, name='ticket_pdf'),
    path('bus/<int:bus_id>/review/', views.submit_review_view, name='submit_review'),
    path('support/faq/', views.faq_support_view, name='faq_support'),

    # Operator
    path('operator/dashboard/', views.operator_dashboard_view, name='operator_dashboard'),
    path('operator/buses/', views.operator_buses_view, name='operator_buses'),
    path('operator/routes/', views.operator_routes_view, name='operator_routes'),
    path('operator/schedules/', views.operator_schedules_view, name='operator_schedules'),

    # Admin
    path('admin-panel/dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin-panel/users/', views.manage_users_view, name='manage_users'),
    path('admin-panel/buses/', views.approve_buses_view, name='approve_buses'),
    path('api/analytics/', views.analytics_api_view, name='analytics_api'),
    path('admin-panel/export-reports/', views.export_reports_view, name='export_reports'),
]
