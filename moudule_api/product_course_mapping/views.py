from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer


class ProductCourseMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List product-course mappings. Filters: ?product_id=&course_id=&is_active=",
        manual_parameters=[
            openapi.Parameter('product_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('course_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: ProductCourseMappingSerializer(many=True)}
    )
    def get(self, request):
        qs = ProductCourseMapping.objects.all()

        product_id = request.GET.get('product_id')
        course_id = request.GET.get('course_id')
        is_active = request.GET.get('is_active')

        if product_id:
            qs = qs.filter(product_id=product_id)
        if course_id:
            qs = qs.filter(course_id=course_id)
        if is_active is not None:
            is_active_bool = is_active.lower() in ['true', '1', 't', 'yes']
            qs = qs.filter(is_active=is_active_bool)

        serializer = ProductCourseMappingSerializer(qs, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=ProductCourseMappingSerializer, responses={201: ProductCourseMappingSerializer})
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(ProductCourseMappingSerializer(obj).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductCourseMappingDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return ProductCourseMapping.objects.get(pk=pk)
        except ProductCourseMapping.DoesNotExist:
            raise Http404

    @swagger_auto_schema(responses={200: ProductCourseMappingSerializer, 404: 'Not Found'})
    def get(self, request, pk):
        obj = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(obj)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=ProductCourseMappingSerializer, responses={200: ProductCourseMappingSerializer})
    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(obj, data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(ProductCourseMappingSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=ProductCourseMappingSerializer, responses={200: ProductCourseMappingSerializer})
    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(ProductCourseMappingSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(responses={204: 'No Content'})
    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
