from .models import Product
from django_filters import FilterSet

class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'sub_category': ['exact'],
            'product_type': ['exact'],
            'price':['gt','lt']

        }