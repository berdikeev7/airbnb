from .models import Country, City, Rule, Property
from modeltranslation.translator import TranslationOptions,register


@register(Country)
class CityTranslationOptions(TranslationOptions):
    fields = ('country_name', )

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name', )


@register(Rule)
class RuleTranslationOptions(TranslationOptions):
    fields = ('rule_name', )


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'address')