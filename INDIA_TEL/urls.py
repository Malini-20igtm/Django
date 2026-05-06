from django.urls import path
from INDIA_TEL import views
urlpatterns = [
    path("hyd/" ,views.hyd, name="hyd"),
    path("warangal/", views.warangal, name="warangal"),
]
