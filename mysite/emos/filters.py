import django_filters
from .models import Quote


class QuoteFilter(django_filters.FilterSet):
    author = django_filters.CharFilter(lookup_expr='icontains')
    text = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Quote
        fields = ['author', 'text']
