from rest_framework import serializers
from .models import AuthUser

class AuthUserSerailizers(serializers.ModelSerializer):

    password2 = serializers.CharField(
        style={'input_type': 'password'},
        write_only=True
    )

    class Meta:
        model = AuthUser
        fields = ['email', 'name', 'password', 'password2', 'tc']

        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):

        password = data.get('password')
        password2 = data.get('password2')

        if password != password2:
            raise serializers.ValidationError(
                "Password and Confirm Password are not same"
            )

        return data

    def create(self, validated_data):

        validated_data.pop('password2')

        user = AuthUser.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password'],
            tc=validated_data['tc']
        )

        return user
    


class UserLoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthUser
        fields = ['email','password']



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthUser
        fields = "__all__"