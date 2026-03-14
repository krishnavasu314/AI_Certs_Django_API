from rest_framework import status
from rest_framework.test import APITestCase

from .models import Vendor


class VendorAPITests(APITestCase):
    def test_create_vendor_and_prevent_duplicate_code(self):
        payload = {
            'name': 'Vendor One',
            'code': 'VEN-001',
            'description': 'Primary vendor',
            'is_active': True,
        }

        response = self.client.post('/api/vendors/', payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Vendor.objects.count(), 1)

        duplicate_response = self.client.post('/api/vendors/', payload, format='json')

        self.assertEqual(duplicate_response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('code', duplicate_response.data)

    def test_patch_vendor(self):
        vendor = Vendor.objects.create(name='Vendor Two', code='VEN-002', description='')

        response = self.client.patch(
            f'/api/vendors/{vendor.id}/',
            {'is_active': False},
            format='json'
        )

        vendor.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(vendor.is_active)
