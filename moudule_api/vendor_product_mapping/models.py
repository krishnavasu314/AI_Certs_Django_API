# vendor_product_mapping/models.py
from django.db import models
from common.models import TimeStampedModel
from vendor.models import Vendor
from product.models import Product

class VendorProductMapping(TimeStampedModel):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='vendor_product_mappings')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='vendor_product_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('vendor', 'product')
        indexes = [
            models.Index(fields=['vendor', 'product']),
        ]

    def __str__(self):
        return f"{self.vendor} -> {self.product} (primary={self.primary_mapping})"
