from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import (
    Pays, Artiste, LieuDeConservation, Materiau, Typologie,
    Tag, Decor, Licence, Oeuvre, Image
)


@admin.register(Pays)
class PaysAdmin(admin.ModelAdmin):
    list_display = ('pays', 'region', 'ville')
    search_fields = ('pays', 'region', 'ville')
    search_help_text = "Rechercher par nom de pays, région ou ville"
    list_filter = ('pays',)
    fieldsets = (
        ('Localisation', {
            'description': 'Informations géographiques du pays.',
            'fields': ('pays', 'region', 'ville')
        }),
    )


@admin.register(Artiste)
class ArtisteAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'pseudonyme', 'role')
    search_fields = ('nom', 'prenom', 'pseudonyme')
    search_help_text = "Rechercher par nom, prénom ou pseudonyme de l'artiste"
    list_filter = ('role',)
    fieldsets = (
        ('Identité', {
            'description': 'Informations personnelles de l\'artiste.',
            'fields': ('nom', 'prenom', 'pseudonyme')
        }),
        ('Rôle', {
            'description': 'Fonction de l\'artiste par rapport à l\'œuvre.',
            'fields': ('role',)
        }),
    )


@admin.register(LieuDeConservation)
class LieuDeConservationAdmin(admin.ModelAdmin):
    list_display = ('nom_lieu', 'nom_collection', 'code_postal', 'pays')
    search_fields = ('nom_lieu', 'nom_collection', 'adresse_lieu', 'pays__pays')
    search_help_text = "Rechercher par nom du lieu, collection, adresse ou pays"
    list_filter = ('pays',)
    fieldsets = (
        ('Identification', {
            'description': 'Nom et collection du lieu de conservation.',
            'fields': ('nom_lieu', 'nom_collection')
        }),
        ('Adresse', {
            'description': 'Adresse physique du lieu.',
            'fields': ('adresse_lieu', 'code_postal', 'pays')
        }),
        ('Web', {
            'description': 'Présence en ligne du lieu.',
            'fields': ('site_web',)
        }),
    )


@admin.register(Materiau)
class MateriauAdmin(admin.ModelAdmin):
    list_display = ('type_materiau','catego_materiau')
    search_fields = ('type_materiau','catego_materiau')
    search_help_text = "Rechercher par nom de matériau (ex: bronze, marbre, huile sur toile...)"
    fieldsets = (
        ('Matériau', {
            'description': 'Matière utilisée dans la fabrication de l\'œuvre.',
            'fields': ('type_materiau','catego_materiau')
        }),
    )


@admin.register(Typologie)
class TypologieAdmin(admin.ModelAdmin):
    list_display = ('type_typologie','catego_typologie')
    search_fields = ('type_typologie','catego_typologie')
    search_help_text = "Rechercher par type typologique (ex: statuette, vase, bas-relief...)"
    fieldsets = (
        ('Typologie', {
            'description': 'Classification typologique de l\'œuvre.',
            'fields': ('type_typologie','catego_typologie')
        }),
    )


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('mot_cle',)
    search_fields = ('mot_cle',)
    search_help_text = "Rechercher par mot-clé"
    fieldsets = (
        ('Tag', {
            'description': 'Mot-clé descriptif associé à une ou plusieurs œuvres.',
            'fields': ('mot_cle',)
        }),
    )


@admin.register(Decor)
class DecorAdmin(admin.ModelAdmin):
    list_display = ('type_decor',)
    search_fields = ('type_decor',)
    search_help_text = "Rechercher par type de décor (ex: floral, géométrique, figuratif...)"
    fieldsets = (
        ('Décor', {
            'description': 'Type de décor présent sur une œuvre.',
            'fields': ('type_decor',)
        }),
    )


@admin.register(Licence)
class LicenceAdmin(admin.ModelAdmin):
    list_display = ('diff_licence',)
    search_fields = ('diff_licence',)
    search_help_text = "Rechercher par type de licence (ex: CC BY, domaine public...)"
    fieldsets = (
        ('Licence', {
            'description': 'Type de licence de diffusion.',
            'fields': ('diff_licence',)
        }),
    )


class ImageInline(admin.TabularInline):
    model = Image
    extra = 1
    verbose_name = 'Image'
    verbose_name_plural = 'Images associées'


@admin.register(Oeuvre)
class OeuvreAdmin(admin.ModelAdmin):
    list_display = ('nom_oeuvre', 'date_creation', 'pays_de_provenance', 'lieu_conservation', 'n_inventaire')
    search_fields = (
        'nom_oeuvre',
        'n_inventaire',
        'pays_de_provenance__pays',
        'artistes__nom',
        'artistes__prenom',
        'lieu_conservation__nom_lieu',
        'lieu_conservation__pays__pays',
    )
    search_help_text = (
        "Rechercher par titre d'œuvre, numéro d'inventaire, pays de provenance, "
        "nom ou prénom d'artiste, lieu de conservation ou pays du lieu"
    )
    list_filter = (
        'lieu_conservation',
        'pays_de_provenance',
        'regne',
        'materiaux',
        'typologies',
        'decors',
    )
    filter_horizontal = ('artistes', 'tags', 'decors', 'materiaux', 'typologies')
    inlines = [ImageInline]
    fieldsets = (
        ('Informations générales', {
            'description': 'Données d\'identification principale de l\'œuvre.',
            'fields': ('nom_oeuvre', 'date_creation', 'n_inventaire', 'source')
        }),
        ('Provenance', {
            'description': 'Pays d\'origine et lieu de conservation actuel.',
            'fields': ('pays_de_provenance', 'lieu_conservation')
        }),
        ('Classification', {
            'description': 'Règne, iconographie et notes libres sur l\'œuvre.',
            'fields': ('regne', 'iconographie', 'note')
        }),
        ('Relations', {
            'description': 'Artistes, tags, décors, matériaux et typologies associés.',
            'fields': ('artistes', 'tags', 'decors', 'materiaux', 'typologies')
        }),
    )


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ('nom_image', 'artiste', 'date', 'taille', 'oeuvre')
    search_fields = ('nom_image', 'artiste', 'oeuvre__nom_oeuvre')
    search_help_text = "Rechercher par titre d'image, photographe ou titre de l'œuvre associée"
    list_filter = ('licences', 'date')
    fieldsets = (
        ('Upllad Image', {
            'description': "La ou on télécharge l'image.",
            'fields': ('image', 'url_source')
        }),
        ('Identification', {
            'description': 'Informations principales de l\'image.',
            'fields': ('nom_image', 'oeuvre')
        }),
        ('Métadonnées', {
            'description': 'Informations techniques et auteur de l\'image.',
            'fields': ('date', 'taille', 'artiste')
        }),
        ('Droits', {
            'description': 'Licence(s) applicable(s) à cette image.',
            'fields': ('licences',)
        }),
    )