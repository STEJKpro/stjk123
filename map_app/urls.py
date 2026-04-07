from django.urls import path
from .views import MapView, LocationsView

urlpatterns = [
    path('', MapView.as_view(), name='map'),
    path('locations/', LocationsView.as_view(), name='locations'),
]
