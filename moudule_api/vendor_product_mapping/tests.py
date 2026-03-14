from rest_framework import status
from rest_framework.test import APITestCase

from product.models import Product
from vendor.models import Vendor

from .models import VendorProductMapping


class VendorProductMappingAPITests(APITestCase):
    def setUp(self):
        self.vendor = Vendor.objects.create(name='Vendor A', code='VEN-A')
        self.product_one = Product.objects.create(name='Product A', code='PROD-A')
        self.product_two = Product.objects.create(name='Product B', code='PROD-B')

    def test_prevent_duplicate_vendor_product_mapping(self):
        payload = {
            'vendor_id': self.vendor.id,
            'product_id': self.product_one.id,
            'primary_mapping': False,
            'is_active': True,
        }

        first_response = self.client.post('/api/vendor-product-mappings/', payload, format='json')
        duplicate_response = self.client.post('/api/vendor-product-mappings/', payload, format='json')

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(duplicate_response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(VendorProductMapping.objects.count(), 1)

    def test_allow_only_one_primary_mapping_per_vendor(self):
        first_payload = {
            'vendor_id': self.vendor.id,
            'product_id': self.product_one.id,
            'primary_mapping': True,
            'is_active': True,
        }
        second_payload = {
            'vendor_id': self.vendor.id,
            'product_id': self.product_two.id,
            'primary_mapping': True,
            'is_active': True,
        }

        first_response = self.client.post('/api/vendor-product-mappings/', first_payload, format='json')
        second_response = self.client.post('/api/vendor-product-mappings/', second_payload, format='json')

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(second_response.status_code, status.HTTP_400_BAD_REQUEST)
