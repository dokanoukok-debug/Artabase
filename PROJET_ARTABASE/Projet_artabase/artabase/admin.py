from django.contrib import admin
from .models import Oeuvre, Image, LieuDeConservation, Materiau, Typologie, Tag, Decor, Licence

@admin.register(Oeuvre)
class OeuvreAdmin(admin.ModelAdmin):
    list_display = ("nom_oeuvre", "date_creation", "pays_de_provenance")
    search_fields = ("nom_oeuvre", "n_inventaire")
    list_filter = ("pays_de_provenance", "regne")
    filter_horizontal = ("materiaux", "typologies", "tags", "decors")


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ("nom_image", "oeuvre", "date")
    search_fields = ("nom_image",)
    filter_horizontal = ("licences",)


admin.site.register(LieuDeConservation)
admin.site.register(Materiau)
admin.site.register(Typologie)
admin.site.register(Tag)
admin.site.register(Decor)
admin.site.register(Licence)