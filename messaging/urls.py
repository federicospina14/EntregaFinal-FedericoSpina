from django.urls import path
from . import views


app_name = 'messaging'


urlpatterns = [
    path('', views.inbox, name='inbox'),
    path('new/', views.send_message, name='new'),
]