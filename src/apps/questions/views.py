from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.


class QuestionIndexView(TemplateView):
    template_name = 'questions/index.html'
