from django.contrib import admin

# Register your models here.
from.models import Students,Course,Employees
admin.site.register(Students)
admin.site.register(Course)
admin.site.register(Employees)
