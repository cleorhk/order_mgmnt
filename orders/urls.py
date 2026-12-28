from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('order/<int:order_id>/status/<str:status>/', views.update_status, name='update_status'),
]