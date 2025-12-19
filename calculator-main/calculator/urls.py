from django.urls import path
from . import views

app_name = 'calculator'

urlpatterns = [
    path('', views.calculator_view, name='calculator'),
    path('calculate/', views.calculate, name='calculate'),
    path('history/', views.history_view, name='history'),
]

from rest_framework.routers import DefaultRouter
from .api_views import HistoryViewSet

router = DefaultRouter()
router.register(r'api/history', HistoryViewSet, basename='history')

urlpatterns += router.urls
