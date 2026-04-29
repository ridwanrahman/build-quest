from django.urls import path
from src.apps.questions.views import QuestionIndexView

app_name = 'questions'

urlpatterns = [
    path('', QuestionIndexView.as_view(), name='index'),
]
