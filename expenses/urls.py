from django.urls import path
from .views import ExpesesListView


urlpatterns = [
    path('home/',ExpesesListView.as_view(),name='home')

]