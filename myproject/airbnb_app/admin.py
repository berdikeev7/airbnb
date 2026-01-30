from django.contrib import admin
from .models import UserProfile, Country, City, Rule, Property, PropertyImage, Booking, Review
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin


class CityInline(admin.TabularInline, TranslationInlineModelAdmin ):
    model = City
    extra = 1

@admin.register(Country)
class CountryAdmin(TranslationAdmin):
    inlines = [CityInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class PropertyAdmin(TranslationAdmin):
    inlines = [PropertyImageInline]
    filter_horizontal = ('rules',)
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



admin.site.register(UserProfile),
admin.site.register(Booking),
admin.site.register(Review),
admin.site.register(Rule),
