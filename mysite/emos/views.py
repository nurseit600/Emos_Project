from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from .models import Quote, Reaction
from .serializers import QuoteSerializer, CreateQuoteSerializer, ReactionSerializer
from .filters import QuoteFilter
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class QuoteListCreateView(generics.ListCreateAPIView):
    queryset = Quote.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = QuoteFilter

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateQuoteSerializer
        return QuoteSerializer


class ReactToQuoteView(APIView):
    def post(self, request, quote_id):
        quote = get_object_or_404(Quote, id=quote_id)
        serializer = ReactionSerializer(data=request.data)
        if serializer.is_valid():
            ip = self.get_client_ip(request)
            emoji = serializer.validated_data['emoji']

            if Reaction.objects.filter(quote=quote, emoji=emoji, ip_address=ip).exists():
                return Response({"detail": "Вы уже оставляли такую реакцию на эту цитату."},
                                status=status.HTTP_400_BAD_REQUEST)

            Reaction.objects.create(quote=quote, emoji=emoji, ip_address=ip)

            updated_quote = Quote.objects.get(id=quote_id)
            return Response(QuoteSerializer(updated_quote).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        return x_forwarded_for.split(',')[0] if x_forwarded_for else request.META.get('REMOTE_ADDR')
