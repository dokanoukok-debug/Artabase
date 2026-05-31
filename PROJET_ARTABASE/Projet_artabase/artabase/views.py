from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Oeuvre, Artiste, LieuDeConservation
from .forms import FormulaireRecherche


# ── ACCUEIL ────────────────────────────────────────────

def home(request):
    context = {
        'nb_oeuvres':   Oeuvre.objects.count(),
        'nb_artistes':  Artiste.objects.count(),
        'nb_lieux':     LieuDeConservation.objects.count(),
    }
    return render(request, 'artabase/home.html', context)


# ── COLLECTION (anciennement page_oeuvres) ─────────────

def page_collection(request):
    # Récupère le paramètre "q" de l'URL (recherche GET)
    query = request.GET.get('q', '').strip()

    # Par défaut toutes les œuvres
    oeuvres = Oeuvre.objects.all()

    # Si l'utilisateur a tapé quelque chose, on filtre
    if query:
        oeuvres = oeuvres.filter(
            Q(nom_oeuvre__icontains=query) |
            Q(date_creation__icontains=query) |
            Q(source__icontains=query) |
            Q(regne__icontains=query) |
            Q(iconographie__icontains=query) |
            Q(note__icontains=query) |
            Q(n_inventaire__icontains=query) |
            Q(artistes__nom__icontains=query) |
            Q(materiaux__type_materiau__icontains=query) |
            Q(typologies__type_typologie__icontains=query) |
            Q(tags__mot_cle__icontains=query) |
            Q(decors__type_decor__icontains=query) |
            Q(pays_de_provenance__pays__icontains=query) |
            Q(lieu_conservation__nom_lieu__icontains=query)
        ).distinct()
    else:
        query = None

    return render(request, 'artabase/pages/page_collection.html', {
        'oeuvres': oeuvres,
        'query':   query,
    })


# ── FICHE OEUVRE ───────────────────────────────────────

def fiche_oeuvre(request, id):
    oeuvre = get_object_or_404(Oeuvre, id=id)
    context = {
        'oeuvre': oeuvre,
    }
    return render(request, 'artabase/fiches/fiche_oeuvre.html', context)


# ── ARTISTES ───────────────────────────────────────────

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


# ── LIEUX ──────────────────────────────────────────────

def page_lieux(request):
    lieux = LieuDeConservation.objects.all().order_by('nom_lieu')
    context = {
        'lieux': lieux,
    }
    return render(request, 'artabase/pages/page_lieux.html', context)


def fiche_lieu(request, id):
    lieu = get_object_or_404(LieuDeConservation, id=id)
    oeuvres = lieu.oeuvre_set.all()
    context = {
        'lieu':    lieu,
        'oeuvres': oeuvres,
    }
    return render(request, 'artabase/fiches/fiche_lieu.html', context)


# ── RECHERCHE AVANCEE (formulaire POST) ────────────────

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
