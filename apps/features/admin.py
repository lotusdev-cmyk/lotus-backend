from django.contrib import admin
from .models import FeatureFlag, BusinessFeature

admin.site.register(FeatureFlag)
admin.site.register(BusinessFeature)