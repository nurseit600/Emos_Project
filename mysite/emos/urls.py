from django.urls import path
from .views import QuoteListCreateView, ReactToQuoteView

urlpatterns = [
    path('quotes/', QuoteListCreateView.as_view()),
    path('quotes/<int:quote_id>/react/', ReactToQuoteView.as_view()),
]
