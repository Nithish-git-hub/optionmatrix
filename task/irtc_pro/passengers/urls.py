from django.urls import path
from . import views
urlpatterns=[
    path("passenger/",view=views.p_details),
    path("all/",view=views.alldetails)
]