from rest_framework import serializers

class StatisticsOverviewSerializer(serializers.Serializer):
    activeTenders = serializers.IntegerField()
    closingSoon = serializers.IntegerField()
    highValueTenders = serializers.IntegerField()
    totalEstimatedValue = serializers.CharField()

class TenderLifecycleSerializer(serializers.Serializer):
    published = serializers.IntegerField()
    corrigendumIssued = serializers.IntegerField()
    bidSubmission = serializers.IntegerField()
    technicalEvaluation = serializers.IntegerField()
    financialEvaluation = serializers.IntegerField()
    awarded = serializers.IntegerField()
    cancelled = serializers.IntegerField()

class DepartmentSerializer(serializers.Serializer):
    name = serializers.CharField()
    tenderCount = serializers.IntegerField()
    color = serializers.CharField()

class AuthoritySerializer(serializers.Serializer):
    authority = serializers.CharField()
    tenderCount = serializers.IntegerField()
    totalValue = serializers.CharField()
    avgValue = serializers.CharField()

class CategoryDistributionSerializer(serializers.Serializer):
    category = serializers.CharField()
    percentage = serializers.IntegerField()
    color = serializers.CharField()

class TenderValueSerializer(serializers.Serializer):
    department = serializers.CharField()
    value = serializers.IntegerField()
    color = serializers.CharField()