
from rest_framework import serializers
from .models import VendorProductMapping
from vendor.models import Vendor
from product.models import Product
from django.db import transaction

class VendorProductMappingSerializer(serializers.ModelSerializer):
    vendor_id = serializers.IntegerField(write_only=True)
    product_id = serializers.IntegerField(write_only=True)
    vendor = serializers.CharField(read_only=True, source='vendor.name')
    product = serializers.CharField(read_only=True, source='product.name')

    class Meta:
        model = VendorProductMapping
        fields = ['id', 'vendor_id', 'product_id', 'vendor', 'product', 'primary_mapping', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'vendor', 'product']

    def validate(self, attrs):
        # check that vendor and product exist and are active
        vendor_id = attrs.get('vendor_id') or getattr(self.instance, 'vendor_id', None)
        product_id = attrs.get('product_id') or getattr(self.instance, 'product_id', None)
        try:
            Vendor.objects.get(pk=vendor_id)
        except Vendor.DoesNotExist:
            raise serializers.ValidationError({"vendor_id": "Vendor does not exist."})
        try:
            Product.objects.get(pk=product_id)
        except Product.DoesNotExist:
            raise serializers.ValidationError({"product_id": "Product does not exist."})

        # Prevent duplicate mapping
        qs = VendorProductMapping.objects.filter(vendor_id=vendor_id, product_id=product_id)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("This vendor-product mapping already exists.")

        # Primary mapping rule: only one primary per vendor
        if attrs.get('primary_mapping'):
            existing_primary = VendorProductMapping.objects.filter(vendor_id=vendor_id, primary_mapping=True)
            if self.instance:
                existing_primary = existing_primary.exclude(pk=self.instance.pk)
            if existing_primary.exists():
                raise serializers.ValidationError("This vendor already has a primary product mapping.")

        return attrs

    def create(self, validated_data):
        with transaction.atomic():
            vendor_id = validated_data.pop('vendor_id')
            product_id = validated_data.pop('product_id')
            obj = VendorProductMapping.objects.create(vendor_id=vendor_id, product_id=product_id, **validated_data)
            return obj

    def update(self, instance, validated_data):
        # allow partial update of primary_mapping / is_active
        vendor_id = validated_data.pop('vendor_id', None)
        product_id = validated_data.pop('product_id', None)

        if vendor_id:
            instance.vendor_id = vendor_id
        if product_id:
            instance.product_id = product_id
        instance.primary_mapping = validated_data.get('primary_mapping', instance.primary_mapping)
        instance.is_active = validated_data.get('is_active', instance.is_active)
        instance.save()
        return instance
