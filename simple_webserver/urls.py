from django.urls import path
from . import views

urlpatterns = [
    path('', views.webserver_view, name='webserver'),
]