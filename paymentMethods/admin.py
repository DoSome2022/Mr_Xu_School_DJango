from django.contrib import admin

# Register your models here.

from .models import PaymentMethods

admin.site.register(PaymentMethods)