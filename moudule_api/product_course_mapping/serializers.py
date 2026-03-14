from rest_framework import serializers
from .models import ProductCourseMapping
from product.models import Product
from course.models import Course
from django.db import transaction


class ProductCourseMappingSerializer(serializers.ModelSerializer):

    product_id = serializers.IntegerField(write_only=True)
    course_id = serializers.IntegerField(write_only=True)

    product = serializers.CharField(read_only=True, source='product.name')
    course = serializers.CharField(read_only=True, source='course.name')

    class Meta:
        model = ProductCourseMapping
        fields = [
            'id',
            'product_id',
            'course_id',
            'product',
            'course',
            'primary_mapping',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'product', 'course']


    def validate(self, attrs):

        product_id = attrs.get('product_id') or getattr(self.instance, 'product_id', None)
        course_id = attrs.get('course_id') or getattr(self.instance, 'course_id', None)

        # check product exists
        try:
            Product.objects.get(pk=product_id)
        except Product.DoesNotExist:
            raise serializers.ValidationError({"product_id": "Product does not exist."})

        # check course exists
        try:
            Course.objects.get(pk=course_id)
        except Course.DoesNotExist:
            raise serializers.ValidationError({"course_id": "Course does not exist."})

        # prevent duplicate mapping
        qs = ProductCourseMapping.objects.filter(
            product_id=product_id,
            course_id=course_id
        )

        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise serializers.ValidationError(
                "This product-course mapping already exists."
            )

        # only one primary course per product
        if attrs.get('primary_mapping'):

            existing_primary = ProductCourseMapping.objects.filter(
                product_id=product_id,
                primary_mapping=True
            )

            if self.instance:
                existing_primary = existing_primary.exclude(pk=self.instance.pk)

            if existing_primary.exists():
                raise serializers.ValidationError(
                    "This product already has a primary course mapping."
                )

        return attrs


    def create(self, validated_data):

        with transaction.atomic():

            product_id = validated_data.pop('product_id')
            course_id = validated_data.pop('course_id')

            obj = ProductCourseMapping.objects.create(
                product_id=product_id,
                course_id=course_id,
                **validated_data
            )

            return obj


    def update(self, instance, validated_data):

        product_id = validated_data.pop('product_id', None)
        course_id = validated_data.pop('course_id', None)

        if product_id:
            instance.product_id = product_id

        if course_id:
            instance.course_id = course_id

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
