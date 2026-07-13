from rest_framework import serializers
import random
from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings
from .models import CustomUser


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

        cache.set(f"user_email:{user.email}", otp, timeout=300)

        send_mail(
            subject='Yout OTP code',
            message=f'Sizning Opt codeingiz: {otp}',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[user.email],
            fail_silently=False
        )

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
        
        cache_key = f"user_email_{email}"
        saved_otp = cache.get(cache_key)

        if saved_otp is None:
            serializers.ValidationError("Invalid OTP")

        if saved_otp != otp:
            serializers.ValidationError("Siz kiritgan otp va emailga yuborilgan otp bir biriga teng emas! ")
        attrs['user'] = user
        return attrs
    
    def save(self, **kwargs):
        user = self.validated_data.get('user')
        user.is_active = True
        user.save()
        cache.delete(f"user_email_{user.email}")
        return user