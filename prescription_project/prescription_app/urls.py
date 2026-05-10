from django.urls import path
from . import views
urlpatterns=[
    path('', views.prescription_list, name='prescription_list'),
    path('add/',views.add_prescription,name='add_prescription'),
    path('patient/<int:id>/', views.patient_detail, name='patient_detail'),
]