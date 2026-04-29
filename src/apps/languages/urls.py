from django.urls import path
from src.apps.languages.views import LanguageIndexView

app_name = 'languages'

urlpatterns = [
    path('', LanguageIndexView.as_view(), name='index'),
]
