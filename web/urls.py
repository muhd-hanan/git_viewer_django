from django.urls import path 
from . import views

app_name = 'web'

urlpatterns = [
    path('',views.index,name='index'),
    path("get_profile/", views.get_profile, name="get_profile"),

    


]