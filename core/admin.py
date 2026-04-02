from django.contrib import admin
from .models import Tenant,User,Lead,Deal

admin.site.register(Tenant)
admin.site.register(User)
admin.site.register(Lead)
admin.site.register(Deal)