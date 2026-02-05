"""Mediconsult URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from Mediconsult_app.views import *
from Mediconsult_app import admin_urls,user_urls,doctor_urls,hospital_urls


urlpatterns = [
    path('admin/',include(admin_urls)),
    path('user/',include(user_urls)),
    path('doctor/',include(doctor_urls)),
    path('hospital/',include(hospital_urls)),


    path('',indexview.as_view(),name = 'index'),
    path('login/',loginview.as_view(),name = 'login'),
    path('signup/',signupview.as_view(),name = 'signup'),
    path('hospital_signup/',hospitalsignupview.as_view(),name = 'hospital_signup'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)