from django.urls import path
from Mediconsult_app.admin_views import *

urlpatterns = [
    path('',indexview.as_view(),name = 'admin_index'),
    path('verify_hospital/',verifyhospitalview.as_view(),name = 'verify_hospital'),
    path('approve_hospital/',approve_hospitalview.as_view(),name = 'approve_hospital'),
    path('reject_hospital/',reject_hospitalview.as_view(),name = 'reject_hospital'),
    path('view_doctor_admin/',viewdoctorview.as_view(),name = 'view_doctor_admin'),
    path('view_user_admin/',viewuserview.as_view(),name = 'view_user_admin'),
    path('view_disease/',viewdiseaseview.as_view(),name = 'admin_view_disease'),
    path('view_complaint/',viewcomplaintview.as_view(),name = 'view_complaint'),
]