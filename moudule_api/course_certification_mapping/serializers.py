from rest_framework import serializers
from .models import CourseCertificationMapping
from course.models import Course
from certification.models import Certification
from django.db import transaction


class CourseCertificationMappingSerializer(serializers.ModelSerializer):

    course_id = serializers.IntegerField(write_only=True)
    certification_id = serializers.IntegerField(write_only=True)

    course = serializers.CharField(read_only=True, source='course.name')
    certification = serializers.CharField(read_only=True, source='certification.name')

    class Meta:
        model = CourseCertificationMapping
        fields = [
            'id',
            'course_id',
            'certification_id',
            'course',
            'certification',
            'primary_mapping',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'course', 'certification']


    def validate(self, attrs):

        course_id = attrs.get('course_id') or getattr(self.instance, 'course_id', None)
        certification_id = attrs.get('certification_id') or getattr(self.instance, 'certification_id', None)

        # check course exists
        try:
            Course.objects.get(pk=course_id)
        except Course.DoesNotExist:
            raise serializers.ValidationError({"course_id": "Course does not exist."})

        # check certification exists
        try:
            Certification.objects.get(pk=certification_id)
        except Certification.DoesNotExist:
            raise serializers.ValidationError({"certification_id": "Certification does not exist."})

        # prevent duplicate mapping
        qs = CourseCertificationMapping.objects.filter(
            course_id=course_id,
            certification_id=certification_id
        )

        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise serializers.ValidationError(
                "This course-certification mapping already exists."
            )

        # only one primary certification per course
        if attrs.get('primary_mapping'):

            existing_primary = CourseCertificationMapping.objects.filter(
                course_id=course_id,
                primary_mapping=True
            )

            if self.instance:
                existing_primary = existing_primary.exclude(pk=self.instance.pk)

            if existing_primary.exists():
                raise serializers.ValidationError(
                    "This course already has a primary certification mapping."
                )

        return attrs


    def create(self, validated_data):

        with transaction.atomic():

            course_id = validated_data.pop('course_id')
            certification_id = validated_data.pop('certification_id')

            obj = CourseCertificationMapping.objects.create(
                course_id=course_id,
                certification_id=certification_id,
                **validated_data
            )

            return obj


    def update(self, instance, validated_data):

        course_id = validated_data.pop('course_id', None)
        certification_id = validated_data.pop('certification_id', None)

        if course_id:
            instance.course_id = course_id

        if certification_id:
            instance.certification_id = certification_id

        instance.primary_mapping = validated_data.get(
            'primary_mapping',
            instance.primary_mapping
        )

        instance.is_active = validated_data.get(
            'is_active',
            instance.is_active
        )

        instance.save()

        return instance
