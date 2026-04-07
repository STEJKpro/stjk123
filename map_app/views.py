from typing import Any

from django.http import HttpRequest
from django.http.response import HttpResponse as HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.


class MapView(TemplateView):
    template_name = "map_app/index.html"
