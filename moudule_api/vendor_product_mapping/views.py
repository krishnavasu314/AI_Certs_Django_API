from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer


class VendorProductMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List vendor-product mappings. Filters: ?vendor_id=&product_id=&is_active=",
        manual_parameters=[
            openapi.Parameter('vendor_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('product_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: VendorProductMappingSerializer(many=True)}
    )
    def get(self, request):
        qs = VendorProductMapping.objects.all()

        vendor_id = request.GET.get('vendor_id')
        product_id = request.GET.get('product_id')
        is_active = request.GET.get('is_active')

        if vendor_id:
            qs = qs.filter(vendor_id=vendor_id)
        if product_id:
            qs = qs.filter(product_id=product_id)
        if is_active is not None:
            is_active_bool = is_active.lower() in ['true', '1', 't', 'yes']
            qs = qs.filter(is_active=is_active_bool)

        serializer = VendorProductMappingSerializer(qs, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=VendorProductMappingSerializer, responses={201: VendorProductMappingSerializer})
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(VendorProductMappingSerializer(obj).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorProductMappingDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return VendorProductMapping.objects.get(pk=pk)
        except VendorProductMapping.DoesNotExist:
            raise Http404

    @swagger_auto_schema(responses={200: VendorProductMappingSerializer, 404: 'Not Found'})
    def get(self, request, pk):
        obj = self.get_object(pk)
        serializer = VendorProductMappingSerializer(obj)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=VendorProductMappingSerializer, responses={200: VendorProductMappingSerializer})
    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = VendorProductMappingSerializer(obj, data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(VendorProductMappingSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=VendorProductMappingSerializer, responses={200: VendorProductMappingSerializer})
    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = VendorProductMappingSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(VendorProductMappingSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(responses={204: 'No Content'})
    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
