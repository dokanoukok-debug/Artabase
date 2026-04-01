from django.db import models


class Artiste(models.Model):
    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50, blank=True)
    pseudonyme = models.CharField(max_length=50, blank=True)
    role = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nom


class LieuDeConservation(models.Model):
    nom_collection = models.CharField(max_length=200)
    nom_lieu = models.CharField(max_length=100)
    adresse_lieu = models.CharField(max_length=200)
    code_postal = models.CharField(max_length=10)
    ville = models.CharField(max_length=50)
    site_web = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nom_lieu


class Materiau(models.Model):
    type_materiau = models.CharField(max_length=100)

    def __str__(self):
        return self.type_materiau


class Typologie(models.Model):
    type_typologie = models.CharField(max_length=100)

    def __str__(self):
        return self.type_typologie


class Tag(models.Model):
    mot_cle = models.CharField(max_length=50)

    def __str__(self):
        return self.mot_cle


class Decor(models.Model):
    type_decor = models.CharField(max_length=50)

    def __str__(self):
        return self.type_decor


class Licence(models.Model):
    diff_licence = models.CharField(max_length=100)

    def __str__(self):
        return self.diff_licence


class Oeuvre(models.Model):
    nom_oeuvre = models.CharField(max_length=100)
    date_creation = models.CharField(max_length=50)
    source = models.CharField(max_length=200)
    pays_de_provenance = models.CharField(max_length=50)
    n_inventaire = models.CharField(max_length=50)
    regne = models.CharField(max_length=50)
    iconographie = models.CharField(max_length=100)
    note = models.TextField(blank=True)


    artistes = models.ManyToManyField(Artiste, blank=True)
    materiaux = models.ManyToManyField(Materiau)
    typologies = models.ManyToManyField(Typologie)
    tags = models.ManyToManyField(Tag, blank=True)
    decors = models.ManyToManyField(Decor, blank=True)

    lieu_conservation = models.ForeignKey(
        LieuDeConservation,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.nom_oeuvre


class Image(models.Model):
    nom_image = models.CharField(max_length=100)
    url_source = models.CharField(max_length=300)
    date = models.DateField()
    taille = models.IntegerField()
    artiste = models.CharField(max_length=50)

    oeuvre = models.ForeignKey(
        Oeuvre,
        on_delete=models.CASCADE,
        related_name="images"
    )

    licences = models.ManyToManyField(Licence)

    def __str__(self):
        return self.nom_image
