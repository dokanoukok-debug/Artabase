from django.urls import path
from . import views

urlpatterns = [

    # ── ACCUEIL ────────────────────────────────────────
    path('',                            views.home,             name='home'),

    # ── COLLECTION ─────────────────────────────────────
    path('collection/',                 views.page_collection,  name='page_collection'),
    path('collection/<int:id>/',        views.fiche_oeuvre,     name='fiche_oeuvre'),

    # ── ARTISTES ───────────────────────────────────────
    path('artistes/',                   views.page_artistes,    name='page_artistes'),
    path('artistes/<int:id>/',          views.fiche_artiste,    name='fiche_artiste'),

    # ── LIEUX ──────────────────────────────────────────
    path('lieux/',                      views.page_lieux,       name='page_lieux'),
    path('lieux/<int:id>/',             views.fiche_lieu,       name='fiche_lieu'),

    # ── RECHERCHE AVANCEE ──────────────────────────────
    path('recherche/',                  views.recherche,        name='recherche'),
]
