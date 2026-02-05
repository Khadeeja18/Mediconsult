from django.urls import path
from Mediconsult_app.doctor_views import *

urlpatterns = [
    path('',indexview.as_view(),name = 'doctor_index'),
    path('add_disease/',adddiseaseview.as_view(),name = 'add_disease'),
    path('view_disease/',viewdiseaseview.as_view(),name = 'view_disease'),
    path('remove_disease/',removediseaseview.as_view(),name = 'remove_disease'),
    path('edit_disease/',editdiseaseview.as_view(),name = 'edit_diesease'),
    path('view_appointment/',viewappointmentview.as_view(),name = 'view_appointment'),
    path('accept_appointment/',acceptappointmentview.as_view(),name = 'accept_appointment'),
    path('reject_appointment/',rejectappointmentview.as_view(),name = 'reject_appointment'),
    path('visited_appointment/',visitedappointmentview.as_view(),name = 'visited_appointment'),
    path('view_feedback/',viewfeedbackview.as_view(),name = 'view_feedback'),
    path('profile/',doctorprofileview.as_view(),name = 'profile'),
    path('edit_ profile/', DoctorEditProfileView.as_view(), name='doctor_edit_profile'),
    path('reconsult_appointment/',Reconsultview.as_view(),name = 'reconsult_appointment'),
    path('reconsult-submit/', reconsult_submit, name='reconsult_submit'),
    path('reconsult-details/<int:appointment_id>/',reconsult_details,name='reconsult_details'),


]