from django.urls import path
from Mediconsult_app.user_views import *

urlpatterns = [
    path('',indexview.as_view(),name = 'user_index'),
    path('hospitals/', ViewHospitals.as_view(), name='view_hospitals'),
    path('hospital/<int:hospital_id>/doctors/',view_doctor.as_view(),name='hospital_doctors'),
    path('single_doctor/',single_doctor.as_view(),name='single_doctor'),
    path('appointment/',appointmentview.as_view(),name='appointment'),
    path('view_appointment_user/',view_appointment_user.as_view(),name='view_appointment_user'),
    path('feedback/',feedbackview.as_view(),name='feedback'),
    path('complaint/',complaintview.as_view(),name='complaint'),
    path('profile/',userprofileview.as_view(),name = 'user_profile'),
    path('user/reconsult-details/<int:appointment_id>/',user_reconsult_details,name='user_reconsult_details'),
    path('user/reconsult-upload/',upload_reconsult_response,name='upload_reconsult_response'),    
    
]