from django.urls import path
from . import views
urlpatterns=[
    path('reg/',view=views.register,name='register'),
    path('login/',view=views.login,name='login'),
     path('', views.register_page, name='register_page'),
    path('login-page/', views.login_page, name='login_page'),
]