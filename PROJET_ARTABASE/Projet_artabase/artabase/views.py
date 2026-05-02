from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Oeuvre, Artiste, LieuDeConservation
from .forms import FormulaireRecherche


def home(request):
    context = {
        'nb_oeuvres':   Oeuvre.objects.count(),
        'nb_artistes':  Artiste.objects.count(),
        'nb_lieux':     LieuDeConservation.objects.count(),
    }
    return render(request, 'artabase/home.html', context)



def page_oeuvres(request):
    oeuvres = Oeuvre.objects.all().order_by('nom_oeuvre')
    context = {
        'oeuvres': oeuvres,
    }
    return render(request, 'artabase/pages/page_oeuvres.html', context)


def fiche_oeuvre(request, id):
    oeuvre = get_object_or_404(Oeuvre, id=id)
    context = {
        'oeuvre': oeuvre,
    }
    return render(request, 'artabase/fiches/fiche_oeuvre.html', context)



def page_artistes(request):
    artistes = Artiste.objects.all().order_by('nom')
    context = {
        'artistes': artistes,
    }
    return render(request, 'artabase/pages/page_artistes.html', context)


def fiche_artiste(request, id):
    artiste = get_object_or_404(Artiste, id=id)
    oeuvres = artiste.oeuvre_set.all()
    context = {
        'artiste': artiste,
        'oeuvres': oeuvres,
    }
    return render(request, 'artabase/fiches/fiche_artiste.html', context)



def recherche(request):
    resultats = Oeuvre.objects.none()
    if request.method == 'POST':
        formulaire = FormulaireRecherche(request.POST)
        if formulaire.is_valid():
            resultats = Oeuvre.objects.all()
            if request.POST.get('texte'):
                resultats = resultats.filter(
                    nom_oeuvre__icontains=request.POST.get('texte')
                )
            if request.POST.get('artiste'):
                param = request.POST.get('artiste')
                resultats = resultats.filter(
                    Q(artistes__nom__icontains=param) |
                    Q(artistes__prenom__icontains=param)
                ).distinct()
            if request.POST.get('pays'):
                resultats = resultats.filter(
                    pays_de_provenance=request.POST.get('pays')
                )
            if request.POST.get('typologie'):
                resultats = resultats.filter(
                    typologies=request.POST.get('typologie')
                )
            if request.POST.get('materiau'):
                resultats = resultats.filter(
                    materiaux=request.POST.get('materiau')
                )
            if request.POST.get('tag'):
                resultats = resultats.filter(
                    tags=request.POST.get('tag')
                )
    else:
        formulaire = FormulaireRecherche()
    context = {
        'formulaire': formulaire,
        'resultats':  resultats,
    }
    return render(request, 'artabase/recherche.html', context)
