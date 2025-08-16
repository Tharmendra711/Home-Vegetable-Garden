from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from decimal import Decimal
import math
from .models import Crop
from . import calculations

def index(request):
    """Main page for the crop planner"""
    crops = Crop.objects.all().order_by('name')
    return render(request, 'crop_planner/index.html', {
        'crops': crops
    })

@csrf_exempt
@require_http_methods(["POST"])
def calculate_plants(request):
    """API endpoint to calculate plant counts"""
    try:
        data = json.loads(request.body)
        
        # Extract plot data
        plot_shape = data.get('plot_shape', 'rectangle')
        plot_dimensions = data.get('plot_dimensions', {})
        margins = data.get('margins', {})
        crops_data = data.get('crops', [])
        allocation_method = data.get('allocation_method', 'equal')
        
        # Calculate plant counts
        result = calculations.calculate_plant_counts(
            plot_shape=plot_shape,
            plot_dimensions=plot_dimensions,
            margins=margins,
            crops_data=crops_data,
            allocation_method=allocation_method
        )
        
        return JsonResponse({
            'success': True,
            'result': result
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)

def crop_list(request):
    """API endpoint to get list of crops"""
    crops = Crop.objects.all().values('id', 'name', 'row_spacing_cm', 'in_row_spacing_cm', 
                                     'category', 'planting_season', 'harvest_time', 
                                     'is_vine', 'is_bush')
    return JsonResponse({
        'success': True,
        'crops': list(crops)
    })
