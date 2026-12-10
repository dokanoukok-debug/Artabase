from django.db import models

# Create your models here.
from django.db import models

class Pays(models.Model):
    pays = models.CharField(max_length=50)
    region = models.CharField(max_length=50, blank=True, null=True)
    ville = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.pays

    class Meta:
        verbose_name = "Pays"
        verbose_name_plural = "Pays"


class Artiste(models.Model):
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=50, blank=True)
    pseudonyme = models.CharField(max_length=50, blank=True)
    role = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Artiste"
        verbose_name_plural = "Artistes"


class LieuDeConservation(models.Model):
    nom_collection = models.CharField(max_length=200)
    nom_lieu = models.CharField(max_length=100)
    adresse_lieu = models.CharField(max_length=200)
    code_postal = models.CharField(max_length=10)
    site_web = models.CharField(max_length=200, blank=True)
    pays = models.ForeignKey(
        Pays,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='lieux'
    )

    def __str__(self):
        return self.nom_lieu

    class Meta:
        verbose_name = "Lieu de conservation"
        verbose_name_plural = "Lieux de conservation"


class Materiau(models.Model):
    type_materiau = models.CharField('Type de matériau' ,max_length=100)
    catego_materiau = models.CharField('Catégorie de matériau',max_length=100, blank=True, null=True)

    def __str__(self):
        return self.type_materiau

    class Meta:
        verbose_name = "Matériau"
        verbose_name_plural = "Matériaux"


class Typologie(models.Model):
    type_typologie = models.CharField('Type de typologie' ,max_length=100)
    catego_typologie = models.CharField('Catégorie de typologie' ,max_length=100, blank=True, null=True)

    def __str__(self):
        return self.type_typologie

    class Meta:
        verbose_name = "Typologie"
        verbose_name_plural = "Typologies"


class Tag(models.Model):
    mot_cle = models.CharField(max_length=50)

    def __str__(self):
        return self.mot_cle

    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tags"


class Decor(models.Model):
    type_decor = models.CharField(max_length=255)

    def __str__(self):
        return self.type_decor

    class Meta:
        verbose_name = "Décor"
        verbose_name_plural = "Décors"


class Licence(models.Model):
    diff_licence = models.CharField(max_length=100)

    def __str__(self):
        return self.diff_licence

    class Meta:
        verbose_name = "Licence"
        verbose_name_plural = "Licences"


class Oeuvre(models.Model):
    nom_oeuvre = models.CharField(max_length=100)
    date_creation = models.CharField(max_length=50)
    source = models.CharField(max_length=200)
    pays_de_provenance = models.ForeignKey(
        Pays,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='oeuvres'
    )
    n_inventaire = models.CharField(max_length=50)
    regne = models.CharField(max_length=50)
    iconographie = models.CharField(max_length=500, blank=True, null=True)
    note = models.TextField(blank=True)
    artistes = models.ManyToManyField(Artiste, blank=True)
    materiaux = models.ManyToManyField(Materiau, blank=True)
    typologies = models.ManyToManyField(Typologie)
    tags = models.ManyToManyField(Tag, blank=True)
    decors = models.ManyToManyField(Decor, blank=True)
    lieu_conservation = models.ForeignKey(
        LieuDeConservation,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.nom_oeuvre

    class Meta:
        verbose_name = "Œuvre"
        verbose_name_plural = "Œuvres"


class Image(models.Model):
    image = models.ImageField(upload_to='image_oeuvre/')
    nom_image = models.CharField(max_length=100)
    url_source = models.CharField(max_length=300)
    date = models.DateField()
    taille = models.IntegerField()
    artiste = models.CharField(max_length=50)
    oeuvre = models.ForeignKey(
        Oeuvre,
        on_delete=models.CASCADE,
        related_name='images', blank=True, null=True
    )
    licences = models.ManyToManyField(Licence)

    def __str__(self):
        return self.nom_image

    class Meta:
        verbose_name = "Image"
        verbose_name_plural = "Images"