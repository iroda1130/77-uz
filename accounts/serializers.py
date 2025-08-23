
from rest_framework import serializers
from django.contrib.auth import get_user_model
User = get_user_model()
class UserOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','email','role']
class SellerCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ['id','username','email','password','role']
        read_only_fields = ['role']
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.role = User.Roles.SELLER
        user.set_password(password)
        user.save()
        return user
