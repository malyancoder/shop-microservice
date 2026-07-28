from django.urls import path
from .views import create_order_view, check_status_view

urlpatterns = [
    path('create/', create_order_view, name='create_order'),
    path('status/<int:order_id>/', check_status_view, name='order_status'),
]
