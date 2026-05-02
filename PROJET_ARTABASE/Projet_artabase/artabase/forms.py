from django import forms
from .models import Pays, Typologie, Materiau, Tag


class FormulaireRecherche(forms.Form):
    texte = forms.CharField(
        label='Titre',
        required=False,
        help_text='Nom de l\'œuvre.'
    )
    artiste = forms.CharField(
        label='Artiste',
        required=False,
        help_text='Nom ou prénom de l\'artiste.'
    )
    pays = forms.ModelChoiceField(
        label='Pays',
        required=False,
        queryset=Pays.objects.all(),
        empty_label='Tous les pays'
    )
    typologie = forms.ModelChoiceField(
        label='Typologie',
        required=False,
        queryset=Typologie.objects.all(),
        empty_label='Toutes les typologies'
    )
    materiau = forms.ModelChoiceField(
        label='Matériau',
        required=False,
        queryset=Materiau.objects.all(),
        empty_label='Tous les matériaux'
    )
    tag = forms.ModelChoiceField(
        label='Tag',
        required=False,
        queryset=Tag.objects.all(),
        empty_label='Tous les tags'
    )
