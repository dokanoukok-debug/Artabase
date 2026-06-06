from django.urls import path
from . import views

urlpatterns = [
    path('',                        views.home,                 name='home'),
    path('collection/',                views.page_collection,         name='page_collection'),
    path('collection/<int:id>/',       views.fiche_oeuvre,         name='fiche_oeuvre'),
    path('artistes/<int:id>/', views.fiche_artiste, name='fiche_artiste'),
    path('about/', views.about, name='about'),
]