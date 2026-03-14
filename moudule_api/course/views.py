from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Course
from .serializers import CourseSerializer


class CourseListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_description="List courses. Optional query: ?is_active=true",
        manual_parameters=[
            openapi.Parameter('is_active', openapi.IN_QUERY, type=openapi.TYPE_BOOLEAN),
        ],
        responses={200: CourseSerializer(many=True)}
    )
    def get(self, request):
        qs = Course.objects.all()
        is_active = request.GET.get('is_active')
        if is_active is not None:
            is_active_bool = is_active.lower() in ['true', '1', 't', 'yes']
            qs = qs.filter(is_active=is_active_bool)
        serializer = CourseSerializer(qs, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=CourseSerializer, responses={201: CourseSerializer})
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(CourseSerializer(obj).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            raise Http404

    @swagger_auto_schema(responses={200: CourseSerializer, 404: 'Not Found'})
    def get(self, request, pk):
        obj = self.get_object(pk)
        serializer = CourseSerializer(obj)
        return Response(serializer.data)

    @swagger_auto_schema(request_body=CourseSerializer, responses={200: CourseSerializer, 400: 'Bad Request'})
    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = CourseSerializer(obj, data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(CourseSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(request_body=CourseSerializer, responses={200: CourseSerializer, 400: 'Bad Request'})
    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = CourseSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(CourseSerializer(obj).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(responses={204: 'No Content'})
    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
