from rest_framework import serializers

from .models import LoansUser

class LoanUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoansUser
        fields = "__all__"
