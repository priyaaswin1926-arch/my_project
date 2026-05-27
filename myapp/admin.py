from django.contrib import admin

# Register your models here.
from .models import Register,Course,Category,Enrollment

admin.site.register(Register)
admin.site.register(Course)
admin.site.register(Category)
admin.site.register(Enrollment)

