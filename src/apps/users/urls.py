from django.urls import path
from src.apps.users.views import UserIndexView

app_name = 'users'

urlpatterns = [
    path('', UserIndexView.as_view(), name='index'),
]
