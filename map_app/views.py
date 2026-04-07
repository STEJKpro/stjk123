from django.http.response import HttpResponse as HttpResponse
from django.views.generic import TemplateView
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
import json
from .models import ClickLocation

# Create your views here.

class MapView(TemplateView):
    template_name = "map_app/index.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Map with Click Points'
        context['active_page'] = 'map'
        return context
    
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            latitude = float(data.get('latitude'))
            longitude = float(data.get('longitude'))
            
            # Создаем кортеж (longitude, latitude) для PostgresPointField
            point = (longitude, latitude)
            
            # Сохраняем в базу данных
            location = ClickLocation.objects.create(point=point)
            
            return JsonResponse({
                'success': True,
                'message': 'Coordinates saved successfully',
                'id': location.id
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': str(e)
            }, status=400)


class LocationsView(TemplateView):
    template_name = "map_app/locations.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        locations = ClickLocation.objects.all().order_by('-created_at')
        # Добавляем вспомогательные свойства для шаблона
        for location in locations:
            if location.point:
                location.longitude, location.latitude = location.point
        context['locations'] = locations
        context['title'] = 'Saved Locations'
        context['active_page'] = 'locations'
        return context

