from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import SiteConfiguration
from .serializers import SiteConfigurationSerializer


class SiteConfigurationView(generics.RetrieveAPIView):
    """Endpoint público para retornar as configurações do site."""

    serializer_class = SiteConfigurationSerializer

    def get_object(self):
        return SiteConfiguration.objects.first()
