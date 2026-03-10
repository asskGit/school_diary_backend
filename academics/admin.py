from django.contrib import admin
from .models import SchoolClass, Subject, Grade, Homework

admin.site.register(SchoolClass)
admin.site.register(Subject)
admin.site.register(Grade)
admin.site.register(Homework)
