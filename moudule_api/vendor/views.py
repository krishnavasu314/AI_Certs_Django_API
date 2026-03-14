# vendor/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Vendor
from .serializers import VendorSerializer
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

class VendorListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List vendors. Optional query: ?is_active=true",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, description="Filter by active true/false", type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: VendorSerializer(many=True)}
    )
    def get(self, request):
        qs = Vendor.objects.all()
        is_active = request.GET.get('is_active')
        if is_active is not None:
            is_active_bool = is_active.lower() in ['true', '1', 't', 'yes']
            qs = qs.filter(is_active=is_active_bool)
        serializer = VendorSerializer(qs, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=VendorSerializer, responses={201: VendorSerializer, 400: 'Bad Request'})
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            vendor = serializer.save()
            return Response(VendorSerializer(vendor).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorDetailAPIView(APIView):
    def get_object(self, pk):
        try:
            return Vendor.objects.get(pk=pk)
        except Vendor.DoesNotExist:
            raise Http404

    @swagger_auto_schema(responses={200: VendorSerializer, 404: 'Not Found'})
    def get(self, request, pk):
        vendor = self.get_object(pk)
        serializer = VendorSerializer(vendor)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=VendorSerializer, responses={200: VendorSerializer, 400: 'Bad Request'})
    def put(self, request, pk):
        vendor = self.get_object(pk)
        serializer = VendorSerializer(vendor, data=request.data)
        if serializer.is_valid():
            vendor = serializer.save()
            return Response(VendorSerializer(vendor).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=VendorSerializer, responses={200: VendorSerializer, 400: 'Bad Request'})
    def patch(self, request, pk):
        vendor = self.get_object(pk)
        serializer = VendorSerializer(vendor, data=request.data, partial=True)
        if serializer.is_valid():
            vendor = serializer.save()
            return Response(VendorSerializer(vendor).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(responses={204: 'No Content'})
    def delete(self, request, pk):
        vendor = self.get_object(pk)
        vendor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
