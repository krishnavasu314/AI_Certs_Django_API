from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class ProductListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List products. Optional query: ?is_active=true",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: ProductSerializer(many=True)}
    )
    def get(self, request):
        qs = Product.objects.all()

        is_active = request.GET.get('is_active')
        if is_active is not None:
            is_active_bool = is_active.lower() in ['true', '1', 't', 'yes']
            qs = qs.filter(is_active=is_active_bool)

        serializer = ProductSerializer(qs, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=ProductSerializer)
    def post(self, request):
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            obj = serializer.save()
            return Response(ProductSerializer(obj).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        obj = self.get_object(pk)
        serializer = ProductSerializer(obj)
        return Response(serializer.data)

    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = ProductSerializer(obj, data=request.data)

        if serializer.is_valid():
            obj = serializer.save()
            return Response(ProductSerializer(obj).data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = ProductSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            obj = serializer.save()
            return Response(ProductSerializer(obj).data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
