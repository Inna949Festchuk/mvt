from django.urls import path
from . import views

app_name = 'maps'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/download-area/', views.download_area, name='download_area'),
    path('api/style/', views.get_style, name='get_style'),
]


