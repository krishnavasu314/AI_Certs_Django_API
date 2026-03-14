from rest_framework import status
from rest_framework.test import APITestCase

from course.models import Course
from product.models import Product

from .models import ProductCourseMapping


class ProductCourseMappingAPITests(APITestCase):
    def setUp(self):
        self.product = Product.objects.create(name='Product A', code='PROD-A')
        self.course_one = Course.objects.create(name='Course A', code='COURSE-A')
        self.course_two = Course.objects.create(name='Course B', code='COURSE-B')

    def test_prevent_duplicate_product_course_mapping(self):
        payload = {
            'product_id': self.product.id,
            'course_id': self.course_one.id,
            'primary_mapping': False,
            'is_active': True,
        }

        first_response = self.client.post('/api/product-course-mappings/', payload, format='json')
        duplicate_response = self.client.post('/api/product-course-mappings/', payload, format='json')

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(duplicate_response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(ProductCourseMapping.objects.count(), 1)

    def test_allow_only_one_primary_mapping_per_product(self):
        first_payload = {
            'product_id': self.product.id,
            'course_id': self.course_one.id,
            'primary_mapping': True,
            'is_active': True,
        }
        second_payload = {
            'product_id': self.product.id,
            'course_id': self.course_two.id,
            'primary_mapping': True,
            'is_active': True,
        }

        first_response = self.client.post('/api/product-course-mappings/', first_payload, format='json')
        second_response = self.client.post('/api/product-course-mappings/', second_payload, format='json')

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(second_response.status_code, status.HTTP_400_BAD_REQUEST)
