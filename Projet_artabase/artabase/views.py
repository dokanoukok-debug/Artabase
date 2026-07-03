from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Oeuvre, Artiste, LieuDeConservation, Materiau, Typologie, Tag, Decor
from .forms import FormulaireRecherche


def home(request):
    context = {
        'nb_oeuvres':   Oeuvre.objects.count(),
        'nb_artistes':  Artiste.objects.count(),
        'nb_lieux':     LieuDeConservation.objects.count(),
    }
    return render(request, 'artabase/home.html', context)


def page_collection(request):
    query = request.GET.get('q', '')
    if query:
        oeuvres = Oeuvre.objects.filter(
            Q(nom_oeuvre__icontains=query) |
            Q(artistes__nom__icontains=query) |
            Q(artistes__prenom__icontains=query)
        ).distinct()
    else:
        oeuvres = Oeuvre.objects.all()

    # 2. Récupération des filtres cochés (via les valeurs envoyées dans l'URL)
    selected_materiaux = request.GET.getlist('materiaux')
    selected_typologies = request.GET.getlist('typologies')
    selected_decors = request.GET.getlist('decors')
    selected_tags = request.GET.getlist('tags')

    # 3. Filtrage dynamique (Remplace les variables de gauche par les champs de ta classe Oeuvre)
    if selected_materiaux:
        # Si ton champ dans Oeuvre s'appelle 'materiaux'
        oeuvres = oeuvres.filter(materiaux__id__in=selected_materiaux)
        
    if selected_typologies:
        # Si ton champ dans Oeuvre s'appelle 'typologies'
        oeuvres = oeuvres.filter(typologies__id__in=selected_typologies)
        
    if selected_decors:
        # Si ton champ dans Oeuvre s'appelle 'decors'
        oeuvres = oeuvres.filter(decors__id__in=selected_decors)
        
    if selected_tags:
        # Si ton champ dans Oeuvre s'appelle 'tags'
        oeuvres = oeuvres.filter(tags__id__in=selected_tags)

    # 4. Envoi du contexte complet pour alimenter le template
    context = {
        'oeuvres': oeuvres.distinct(),
        'query': query,
        
        # Les modèles entiers pour afficher les listes à facettes
        'tous_materiaux': Materiau.objects.all(),
        'toutes_typologies': Typologie.objects.all(),
        'tous_decors': Decor.objects.all(),
        'tous_tags': Tag.objects.all(),
        
        # Maintien des filtres cochés à l'écran après rechargement de la page
        'selected_materiaux': [int(x) for x in selected_materiaux if x.isdigit()],
        'selected_typologies': [int(x) for x in selected_typologies if x.isdigit()],
        'selected_decors': [int(x) for x in selected_decors if x.isdigit()],
        'selected_tags': [int(x) for x in selected_tags if x.isdigit()],
    }

    return render(request, 'artabase/pages/page_collection.html', context)


def fiche_oeuvre(request, id):
    oeuvre = get_object_or_404(Oeuvre, id=id)
    context = {
        'oeuvre': oeuvre,
    }
    return render(request, 'artabase/fiches/fiche_oeuvre.html', context)

def fiche_artiste(request, id):
    artiste = get_object_or_404(Artiste, id=id)
    oeuvres = artiste.oeuvre_set.all()
    context = {
        'artiste': artiste,
        'oeuvres': oeuvres,
    }
    return render(request, 'artabase/fiches/fiche_artiste.html', context)

def about(request):
    team_members = [ 
         {
            'role': 'Commanditaire : ',
            'name': 'Fanny Fréminé Garcia',
            'desc': 'Centre d\'Études Supérieures de la Renaissance',
        },
        {
            'role': 'Chef d\'équipe et responsable du maquettage & développement web : ',
            'name': 'Adéline Dubois',
            'desc': 'Master Humanités Numériques au CESR',
            
        },
         {
            'role': 'Maquettage & développement web : ',
            'name': 'Thamra Halim',
            'desc': 'Master Humanités Numériques au CESR',
        },
         {
            'role': 'Modélisation & intégration des données : ',
            'name': 'Kokou Dokanu',
            'desc': 'Master Humanités Numériques au CESR',
        },
         {
            'role': 'Modélisation & intégration des données : ',
            'name': 'Youvens Damus',
            'desc': 'Master Humanités Numériques au CESR',
        } 
    ]
    
    context = {
        'team_members': team_members,
    }
    return render(request, 'artabase/pages/about.html', context)