from django.shortcuts import render
from rest_framework.response import Response
from StudApp.models import StudentDb
from StudApp.serializers import StudentSerializer
from rest_framework import viewsets

# Create your views here.

class StudentView(viewsets.ModelViewSet):
    queryset = StudentDb.objects.all()
    serializer_class = StudentSerializer
