from django.urls import path
from . import views, view_peta

urlpatterns = [
    path('welcome/', views.welcome, name='welcome'),
    path('petasatu/', view_peta.petasatu, name='petasatu'),
    path('petaindonesia/provinsi/', view_peta.peta_provinsi, name='peta_provinsi'),
    path('petaindonesia/petani_jawa/', view_peta.petani_jawa, name='petani_jawa'),
]