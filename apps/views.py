from rest_framework.views import APIView
from rest_framework.response import Response
from .models import HomePage
from .serializers import HomePageSerializer

class HomePageView(APIView):

    def get(self, request):
        data = HomePage.objects.first()
        serializer = HomePageSerializer(data)
        return Response(serializer.data)
    


    from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Plant, Category
from .serializers import PlantSerializer, CategorySerializer


class PlantList(APIView):

    def get(self, request):

        category = request.GET.get("category")
        min_price = request.GET.get("min")
        max_price = request.GET.get("max")

        plants = Plant.objects.all()

        if category and category != "all":
            plants = plants.filter(category__name=category)
        if min_price:
            plants = plants.filter(price__gte=min_price)

        if max_price:
            plants = plants.filter(price__lte=max_price)

        serializer = PlantSerializer(plants, many=True)

        return Response(serializer.data)


class CategoryList(APIView):

    def get(self, request):

        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)

        return Response(serializer.data)



from rest_framework.generics import RetrieveAPIView
from rest_framework.response import Response
from .models import Plant
from .serializers import PlantSerializer
class PlantDetailView(RetrieveAPIView):
    queryset = Plant.objects.all()
    serializer_class = PlantSerializer




    # blog/views.py
from rest_framework import generics
from .models import Blog
from .serializers import BlogSerializer

# GET ALL BLOGS
class BlogListView(generics.ListAPIView):
    queryset = Blog.objects.all().order_by('-created_at')
    serializer_class = BlogSerializer

# GET SINGLE BLOG (for future Read More page)
class BlogDetailView(generics.RetrieveAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer