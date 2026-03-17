from django.db import models

class HomePage(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    button_text = models.CharField(max_length=100)
    image = models.ImageField(upload_to="homepage/")
    
    def __str__(self):
        return self.title





        from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Plant(models.Model):

    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="plants"
    )

    image = models.ImageField(upload_to="plants/")
    rating = models.IntegerField(default=4)
    description = models.TextField(blank=True, null=True)
    size = models.CharField(max_length=100, blank=True, null=True)
    height = models.CharField(max_length=100 ,blank=True, null=True)
    humidity = models.CharField(max_length=100 ,blank=True, null=True)
    def __str__(self):
        return self.name
    



    # blog/models.py
from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='blogs/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



