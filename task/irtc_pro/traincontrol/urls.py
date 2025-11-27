from django.urls import path
from . import views
urlpatterns=[
    path('train/',view=views.train)
]