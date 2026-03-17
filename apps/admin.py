from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import HomePage

@admin.register(HomePage)
class HomeAdmin(admin.ModelAdmin):
    list_display = ['title']



from django.contrib import admin
from .models import Plant, Category

admin.site.register(Category)
admin.site.register(Plant)



# blog/admin.py
from django.contrib import admin
from .models import Blog

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)