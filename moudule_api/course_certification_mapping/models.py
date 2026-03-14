from django.db import models
from common.models import TimeStampedModel
from course.models import Course
from certification.models import Certification


class CourseCertificationMapping(TimeStampedModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course_certification_mappings')
    certification = models.ForeignKey(Certification, on_delete=models.CASCADE, related_name='course_certification_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('course', 'certification')
        indexes = [
            models.Index(fields=['course', 'certification']),
        ]

    def __str__(self):
        return f"{self.course} -> {self.certification} (primary={self.primary_mapping})"
