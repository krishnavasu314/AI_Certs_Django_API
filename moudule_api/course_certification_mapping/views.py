from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer


class CourseCertificationMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List course-certification mappings. Filters: ?course_id=&certification_id=&is_active=",
        manual_parameters=[
            openapi.Parameter('course_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('certification_id', openapi.IN_QUERY, type=openapi.TYPE_INTEGER),
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: CourseCertificationMappingSerializer(many=True)}
    )
    def get(self, request):
        qs = CourseCertificationMapping.objects.all()

        course_id = request.GET.get('course_id')
        certification_id = request.GET.get('certification_id')
        is_active = request.GET.get('is_active')

        if course_id:
            qs = qs.filter(course_id=course_id)
        if certification_id:
            qs = qs.filter(certification_id=certification_id)
        if is_active is not None:
            is_active_bool = is_active.lower() in ['true', '1', 't', 'yes']
            qs = qs.filter(is_active=is_active_bool)

        serializer = CourseCertificationMappingSerializer(qs, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=CourseCertificationMappingSerializer, responses={201: CourseCertificationMappingSerializer})
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(CourseCertificationMappingSerializer(obj).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseCertificationMappingDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return CourseCertificationMapping.objects.get(pk=pk)
        except CourseCertificationMapping.DoesNotExist:
            raise Http404

    @swagger_auto_schema(responses={200: CourseCertificationMappingSerializer, 404: 'Not Found'})
    def get(self, request, pk):
        obj = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(obj)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=CourseCertificationMappingSerializer, responses={200: CourseCertificationMappingSerializer})
    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(obj, data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(CourseCertificationMappingSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=CourseCertificationMappingSerializer, responses={200: CourseCertificationMappingSerializer})
    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(CourseCertificationMappingSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(responses={204: 'No Content'})
    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
