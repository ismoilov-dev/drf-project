from rest_framework import serializers
import random
from django.core.cache import cache
from .models import CustomUser
from apps.accounts.tasks import send_otp_email

class RegisterSerializers(serializers.ModelSerializer):
    email = serializers.EmailField()
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password']
    
    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            is_active=False
        )
    
        otp = str(random.randint(100000, 999999))

        cache.set(f"otp:{user.email}", otp, timeout=300)

        send_otp_email.delay(user.email, otp)

        return user

class LoginSerilaizers(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField()

    def validate(self, attrs):
        email = attrs['email']
        otp = attrs['otp']

        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError("Bu email database da yuq! ")
        
        cache_key = f"otp:{email}"
        saved_otp = cache.get(cache_key)

        if saved_otp is None:
            raise serializers.ValidationError("OTP muddati tugagan yoki topilmadi")

        if saved_otp != otp:
            raise serializers.ValidationError("OTP noto'g'ri")
        attrs['user'] = user
        return attrs
    
    def save(self, **kwargs):
        user = self.validated_data.get('user')
        user.is_active = True
        user.save()
        cache.delete(f"otp:{user.email}")
        return user
