from rest_framework import status
from rest_framework.test import APITestCase

from certification.models import Certification
from course.models import Course

from .models import CourseCertificationMapping


class CourseCertificationMappingAPITests(APITestCase):
    def setUp(self):
        self.course = Course.objects.create(name='Course A', code='COURSE-A')
        self.certification_one = Certification.objects.create(name='Certification A', code='CERT-A')
        self.certification_two = Certification.objects.create(name='Certification B', code='CERT-B')

    def test_prevent_duplicate_course_certification_mapping(self):
        payload = {
            'course_id': self.course.id,
            'certification_id': self.certification_one.id,
            'primary_mapping': False,
            'is_active': True,
        }

        first_response = self.client.post('/api/course-certification-mappings/', payload, format='json')
        duplicate_response = self.client.post('/api/course-certification-mappings/', payload, format='json')

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(duplicate_response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(CourseCertificationMapping.objects.count(), 1)

    def test_allow_only_one_primary_mapping_per_course(self):
        first_payload = {
            'course_id': self.course.id,
            'certification_id': self.certification_one.id,
            'primary_mapping': True,
            'is_active': True,
        }
        second_payload = {
            'course_id': self.course.id,
            'certification_id': self.certification_two.id,
            'primary_mapping': True,
            'is_active': True,
        }

        first_response = self.client.post('/api/course-certification-mappings/', first_payload, format='json')
        second_response = self.client.post('/api/course-certification-mappings/', second_payload, format='json')

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(second_response.status_code, status.HTTP_400_BAD_REQUEST)
