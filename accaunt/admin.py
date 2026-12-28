from django.contrib import admin
from .models import *
from pindodo.models import *


admin.site.register(CustomUser)
admin.site.register(Profile)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(GroupDeal)
admin.site.register(Participation)
admin.site.register(Order)
