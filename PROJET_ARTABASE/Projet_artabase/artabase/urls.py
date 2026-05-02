from django.urls import path
from . import views

urlpatterns = [
    path('',                        views.home,                 name='home'),
    path('oeuvres/',                views.page_oeuvres,         name='page_oeuvres'),
    path('oeuvres/<int:id>/',       views.fiche_oeuvre,         name='fiche_oeuvre'),
    path('artistes/',               views.page_artistes,        name='page_artistes'),
    path('artistes/<int:id>/',      views.fiche_artiste,        name='fiche_artiste'),
    path('recherche/',              views.recherche,            name='recherche'),
]