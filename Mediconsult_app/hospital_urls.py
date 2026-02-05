from django.urls import path
from Mediconsult_app.hospital_views import *

urlpatterns = [
    path('',indexview.as_view(),name = 'hospital_index'),
    path('add_doctor/',adddoctorview.as_view(),name = 'add_doctor'),
    path('view_doctor/',viewdoctorview.as_view(),name = 'view_doctor'),
    path('remove_doctor/',removedoctorview.as_view(),name = 'remove_doctor'),
    path('edit_doctor/',editdoctorview.as_view(),name = 'edit_doctor'),
    path('view_hsptl_appointment/',viewhsptlappointmentview.as_view(),name = 'view_hsptl_appointment'),
    path('hospital_profile/',hospitalprofileview.as_view(),name = 'hospital_profile'),
]