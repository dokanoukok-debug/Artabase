from django.db import models


class Pays(models.Model):
    pays   = models.CharField(max_length=200)
    region = models.CharField(max_length=200, blank=True, null=True)
    ville  = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.pays

    class Meta:
        verbose_name        = "Pays"
        verbose_name_plural = "Pays"


class Artiste(models.Model):
    # creator Tropy : jusqu'à 177 cars (ex. "Fabrication vénitienne (?) (vase) ; orfèvre florentin...")
    nom        = models.CharField(max_length=300)
    prenom     = models.CharField(max_length=200, blank=True)
    pseudonyme = models.CharField(max_length=200, blank=True)
    role       = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name        = "Artiste"
        verbose_name_plural = "Artistes"


class LieuDeConservation(models.Model):
    nom_collection = models.CharField(max_length=300)
    nom_lieu       = models.CharField(max_length=200)
    adresse_lieu   = models.CharField(max_length=300)
    code_postal    = models.CharField(max_length=10)
    site_web       = models.CharField(max_length=300, blank=True)
    pays           = models.ForeignKey(
        Pays,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='lieux'
    )

    def __str__(self):
        return self.nom_lieu

    class Meta:
        verbose_name        = "Lieu de conservation"
        verbose_name_plural = "Lieux de conservation"


class Materiau(models.Model):
    # identifier Tropy : jusqu'à 87 cars
    type_materiau = models.CharField(max_length=300)

    def __str__(self):
        return self.type_materiau

    class Meta:
        verbose_name        = "Matériau"
        verbose_name_plural = "Matériaux"


class Typologie(models.Model):
    # type Tropy : jusqu'à 21 cars (marge large pour la suite)
    type_typologie = models.CharField(max_length=200)

    def __str__(self):
        return self.type_typologie

    class Meta:
        verbose_name        = "Typologie"
        verbose_name_plural = "Typologies"


class Tag(models.Model):
    mot_cle = models.CharField(max_length=200)

    def __str__(self):
        return self.mot_cle

    class Meta:
        verbose_name        = "Tag"
        verbose_name_plural = "Tags"


class Decor(models.Model):
    # box Tropy : jusqu'à 126 cars
    type_decor = models.CharField(max_length=300)

    def __str__(self):
        return self.type_decor

    class Meta:
        verbose_name        = "Décor"
        verbose_name_plural = "Décors"


class Licence(models.Model):
    diff_licence = models.CharField(max_length=200)

    def __str__(self):
        return self.diff_licence

    class Meta:
        verbose_name        = "Licence"
        verbose_name_plural = "Licences"


class Oeuvre(models.Model):
    # title Tropy      : jusqu'à 73 cars
    nom_oeuvre          = models.CharField(max_length=300)
    # date Tropy        : jusqu'à 47 cars
    date_creation       = models.CharField(max_length=100)
    # source Tropy      : jusqu'à 91 cars
    source              = models.CharField(max_length=500)
    pays_de_provenance  = models.ForeignKey(
        Pays,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='oeuvres'
    )
    # folder Tropy      : jusqu'à 25 cars
    n_inventaire        = models.CharField(max_length=200)
    regne               = models.CharField(max_length=200)
    # box Tropy (brut)  : jusqu'à 126 cars
    iconographie        = models.CharField(max_length=500)
    # notes photo       : jusqu'à 2754 cars → TextField obligatoire
    note                = models.TextField(blank=True)
    artistes            = models.ManyToManyField(Artiste, blank=True)
    materiaux           = models.ManyToManyField(Materiau)
    typologies          = models.ManyToManyField(Typologie)
    tags                = models.ManyToManyField(Tag, blank=True)
    decors              = models.ManyToManyField(Decor, blank=True)
    lieu_conservation   = models.ForeignKey(
        LieuDeConservation,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.nom_oeuvre

    class Meta:
        verbose_name        = "Œuvre"
        verbose_name_plural = "Œuvres"


class Image(models.Model):
    nom_image  = models.CharField(max_length=300)
    url_source = models.CharField(max_length=500)
    date       = models.DateField()
    taille     = models.IntegerField()
    artiste    = models.CharField(max_length=300)
    oeuvre     = models.ForeignKey(
        Oeuvre,
        on_delete=models.CASCADE,
        related_name='images'
    )
    licences   = models.ManyToManyField(Licence)

    def __str__(self):
        return self.nom_image

    class Meta:
        verbose_name        = "Image"
        verbose_name_plural = "Images"
