from django.contrib import admin
from .models import item, details,categories,Cart

# admin register items
admin.site.register(item)
admin.site.register(details)
admin.site.register(categories)
admin.site.register(Cart)
