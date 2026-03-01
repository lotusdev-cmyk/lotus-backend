import uuid
from django.db import models


class FeatureFlag(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    code = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.code


class BusinessFeature(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    business = models.ForeignKey(
        "businesses.Business",
        on_delete=models.CASCADE,
        related_name="features"
    )

    feature = models.ForeignKey(
        FeatureFlag,
        on_delete=models.CASCADE
    )

    is_enabled = models.BooleanField(default=True)

    class Meta:
        unique_together = ("business", "feature")

    def __str__(self):
        return f"{self.business.name} - {self.feature.code}"