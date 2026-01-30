from .models import Property
from django_filters.rest_framework import FilterSet

class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'city': ['exact'],
            'title': ['exact'],
            'price_per_night': ['gt', 'lt']
        }