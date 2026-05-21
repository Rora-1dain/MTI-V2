from django.contrib import admin
from .models import MedicalTip, FoodSubstitution


@admin.register(MedicalTip)
class MedicalTipAdmin(admin.ModelAdmin):
    list_display  = ('title', 'category', 'tag', 'source', 'views', 'likes', 'is_active', 'date')
    list_filter   = ('category', 'is_active')
    search_fields = ('title', 'tag', 'source')
    list_editable = ('is_active',)
    ordering      = ('-date',)
    fieldsets = (
        ('Informasi Artikel', {
            'fields': ('title', 'category', 'tag', 'icon', 'excerpt', 'content')
        }),
        ('Sumber & Link Eksternal', {
            'fields': ('source', 'link'),
        }),
        ('Statistik', {
            'fields': ('views', 'likes', 'is_active'),
        }),
    )


@admin.register(FoodSubstitution)
class FoodSubstitutionAdmin(admin.ModelAdmin):
    list_display  = ('food_icon', 'food_name', 'alternative_icon', 'healthy_alternative', 'benefit_tag', 'calorie_diff', 'is_active')
    list_filter   = ('benefit_tag', 'is_active')
    search_fields = ('food_name', 'healthy_alternative')
    list_editable = ('is_active',)
    ordering      = ('food_name',)

    fieldsets = (
        ('Makanan Asal', {
            'fields': ('food_name', 'food_icon'),
            'description': 'Makanan yang ingin dikurangi/diganti oleh user.'
        }),
        ('Alternatif Sehat', {
            'fields': ('healthy_alternative', 'alternative_icon', 'benefit_tag', 'calorie_diff', 'description'),
        }),
        ('Artikel Terkait & Status', {
            'fields': ('related_tags', 'is_active'),
            'description': 'Tag digunakan untuk mencari artikel kesehatan yang relevan.'
        }),
    )