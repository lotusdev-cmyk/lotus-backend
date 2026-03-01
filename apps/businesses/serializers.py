from rest_framework import serializers
from .models import Business, Branch


class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ["id", "name", "address"]


class PublicBusinessSerializer(serializers.ModelSerializer):
    branches = BranchSerializer(many=True, read_only=True)

    class Meta:
        model = Business
        fields = ["id", "name", "slug", "branches"]