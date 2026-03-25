from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/countries/', views.fetch_from_api, name='countries'),
    path('date-test/', views.date_test, name='date_test'),   # ← New route
]