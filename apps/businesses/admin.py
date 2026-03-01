from django.contrib import admin
from .models import Business, Branch, BusinessUser


admin.site.register(Business)
admin.site.register(Branch)
admin.site.register(BusinessUser)