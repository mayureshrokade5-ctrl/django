from django.contrib import admin
from .models import User, Book_ground, Admin, Event

admin.site.register(User)
admin.site.register(Book_ground)
admin.site.register(Admin)
admin.site.register(Event)

# Register your models here.
