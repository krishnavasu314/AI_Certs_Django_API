from django.db import models
from common.models import TimeStampedModel
from product.models import Product
from course.models import Course


class ProductCourseMapping(TimeStampedModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_course_mappings')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='product_course_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('product', 'course')
        indexes = [
            models.Index(fields=['product', 'course']),
        ]

    def __str__(self):
        return f"{self.product} -> {self.course} (primary={self.primary_mapping})"
