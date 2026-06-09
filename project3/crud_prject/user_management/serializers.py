from rest_framework.serializers import ModelSerializer
from .models import CrudUser,CrudAdditionalDetails,LoanDetails

class CrudUserSerializer(ModelSerializer):
    class Meta:
        model = CrudUser
        fields = '__all__'

class CrudUserAdditionalInfoSerializer(ModelSerializer):
    user = CrudUserSerializer(read_only=True)

    class Meta:
        model = CrudAdditionalDetails
        fields = "__all__"

class LoanDetailsSerializer(ModelSerializer):
    class Meta:
        model = LoanDetails
        fields ="__all__"