from django.urls import path
from . import views

urlpatterns = [
    path('sensors/', views.SensorListCreateView.as_view(), name='sensor-list-create'),
    path('sensors/<int:pk>/', views.SensorDetailUpdateView.as_view(), name='sensor-detail-update'),
    path('measurements/', views.MeasurementCreateView.as_view(), name='measurement-create'),
]